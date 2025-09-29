from typing import TypedDict, Dict, List
from pathlib import Path
from .utils import (
    run_pytest_with_coverage,
    parse_coverage_xml,
    run_pylint_json,
    pylint_line_scores,
    parse_project_ast,
    sbfl_basic_scores,
)
from .scoring import combine_scores
from .llm import llm_score_candidates

class State(TypedDict, total=False):
    project_dir: str
    coverage_xml: str
    coverage_exec: Dict[str, set]
    pylint_raw: List[dict]
    pylint_scores: Dict[str, Dict[int, int]]
    # AST summary per file
    ast_summary: Dict[str, dict]
    # SBFL-like scores per line
    sbfl_scores: Dict[str, Dict[int, float]]
    llm_scores: Dict[str, Dict[int, float]]
    llm_reasons: Dict[str, Dict[int, str]]
    ranked: List

def test_reviewer_node(state: State) -> State:
    project = Path(state["project_dir"]).resolve()
    covxml = run_pytest_with_coverage(project)
    executed = parse_coverage_xml(covxml)
    return {**state, "coverage_xml": str(covxml), "coverage_exec": executed}

def source_code_reviewer_node(state: State) -> State:
    project = Path(state["project_dir"]).resolve()
    diags = run_pylint_json(project)
    scores = pylint_line_scores(diags)
    return {**state, "pylint_raw": diags, "pylint_scores": scores}

def ast_node(state: State) -> State:
    """
    Parse AST for all Python files and store a compact summary.
    Kept lightweight to avoid heavy dependencies; useful for ranking features.
    """
    project = Path(state["project_dir"]).resolve()
    summary = parse_project_ast(project)
    return {**state, "ast_summary": summary}

def llm_reviewer_node(state: State) -> State:
    """
    Gather candidate lines (union of coverage-executed + pylint lines),
    ask Gemini to assign suspicion, and record scores+reasons.
    """
    project = Path(state["project_dir"]).resolve()
    cov = state.get("coverage_exec", {}) or {}
    lint = state.get("pylint_scores", {}) or {}

    # Build candidates {file: [lines]}
    candidates: Dict[str, List[int]] = {}
    for f, lines in cov.items():
        if lines:
            candidates.setdefault(f, []).extend(list(lines))
    for f, line_scores in lint.items():
        if line_scores:
            candidates.setdefault(f, []).extend(list(line_scores.keys()))
    # dedupe
    for f in list(candidates.keys()):
        candidates[f] = sorted(set(candidates[f]))

    llm_scores, llm_reasons = llm_score_candidates(project, candidates)
    return {**state, "llm_scores": llm_scores, "llm_reasons": llm_reasons}

def sbfl_node(state: State) -> State:
    """
    Compute simple SBFL-style suspiciousness per executed line using coverage and static issues.
    This is a pragmatic approximation that does not require per-test spectra.
    """
    cov = state.get("coverage_exec", {}) or {}
    lint = state.get("pylint_scores", {}) or {}
    sbfl = sbfl_basic_scores(cov, lint)
    return {**state, "sbfl_scores": sbfl}

def ranker_node(state: State) -> State:
    ranked = combine_scores(
        state.get("coverage_exec", {}),
        state.get("pylint_scores", {}),
        state.get("llm_scores", {}),
        state.get("llm_reasons", {}),
        state.get("sbfl_scores", {}),
        state.get("ast_summary", {}),
    )
    return {**state, "ranked": ranked}
