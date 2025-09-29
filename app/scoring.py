from collections import defaultdict

def combine_scores(
    coverage_exec,    # {file: {lines}}
    pylint_scores,    # {file: {line: score}}
    llm_scores=None,  # {file: {line: 0..1}}
    llm_reasons=None, # {file: {line: str}}
    sbfl_scores=None, # {file: {line: 0..1}}
    ast_summary=None, # {file: {functions/classes/...}}
    cov_weight=2.0,
    lint_weight=1.0,
    llm_weight=3.0,
    sbfl_weight=2.5,
    ast_weight=0.5,
):
    """
    Combine multiple signals into a ranked list.
    Added lightweight SBFL and AST contributions.
    """
    scores = defaultdict(float)
    reasons = defaultdict(list)

    # coverage as prior
    for f, lines in (coverage_exec or {}).items():
        for ln in lines:
            scores[(f, ln)] += cov_weight
            reasons[(f, ln)].append("covered_by_failing_tests")

    # pylint/static issues
    for f, line_scores in (pylint_scores or {}).items():
        for ln, s in line_scores.items():
            scores[(f, ln)] += lint_weight * s
            reasons[(f, ln)].append(f"pylint+{s}")

    # LLM flags
    for f, line_scores in (llm_scores or {}).items():
        for ln, s in line_scores.items():
            scores[(f, ln)] += llm_weight * float(s)
            msg = (llm_reasons or {}).get(f, {}).get(ln, "llm_flag")
            reasons[(f, ln)].append(f"llm:{msg}")

    # SBFL-like scores
    for f, line_scores in (sbfl_scores or {}).items():
        for ln, s in line_scores.items():
            scores[(f, ln)] += sbfl_weight * float(s)
            reasons[(f, ln)].append(f"sbfl:{s:.2f}")

    # AST context: gently boost first lines of functions/classes
    for f, summary in (ast_summary or {}).items():
        funs = (summary or {}).get("functions", [])
        clss = (summary or {}).get("classes", [])
        for item in funs + clss:
            ln = int(item.get("line", 0) or 0)
            if ln:
                scores[(f, ln)] += ast_weight
                tag = "func" if item in funs else "class"
                reasons[(f, ln)].append(f"ast:{tag}_entry")

    ranked = sorted(
        [(f, ln, sc, reasons[(f, ln)]) for (f, ln), sc in scores.items()],
        key=lambda x: x[2], reverse=True
    )
    return ranked
