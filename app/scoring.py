from collections import defaultdict

def combine_scores(
    coverage_exec,    # {file: {lines}}
    pylint_scores,    # {file: {line: score}}
    llm_scores=None,  # {file: {line: 0..1}}
    llm_reasons=None, # {file: {line: str}}
    cov_weight=2.0,
    lint_weight=1.0,
    llm_weight=3.0,   # give LLM a strong say but keep coverage important
):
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

    ranked = sorted(
        [(f, ln, sc, reasons[(f, ln)]) for (f, ln), sc in scores.items()],
        key=lambda x: x[2], reverse=True
    )
    return ranked
