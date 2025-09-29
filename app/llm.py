import os
from typing import Dict, List, Tuple
from pathlib import Path
import google.generativeai as genai
from google import genai
MODEL_NAME = "gemini-1.5-flash"  # good + fast; works on free tier

def _maybe_setup():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None
    genai.configure(api_key=api_key)
    return genai.GenerativeModel(MODEL_NAME)

def _read_lines(path: Path, start: int, end: int) -> str:
    try:
        txt = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        s = max(1, start)
        e = min(len(txt), end)
        snippet = "\n".join(f"{i+1:>4}: {txt[i]}" for i in range(s-1, e))
        return snippet
    except Exception:
        return ""

SYSTEM_HINT = (
    "You are helping with **bug localization**. You will receive a code snippet with "
    "line numbers and a brief test failure summary. Return a JSON array of objects "
    "with fields: line (int), suspicion (0..1), reason (short string). "
    "Focus on logic errors likely to cause the failing test."
)

USER_TEMPLATE = """\
PROJECT: {proj}

FAILING TEST SUMMARY (brief):
{fail_summary}

FILE: {file}
CANDIDATE LINES: {lines}

CONTEXT (lines around candidates):
{context}

Return ONLY valid JSON like:
[{{"line": 23, "suspicion": 0.82, "reason": "division by zero risk"}}]
"""

def llm_score_candidates(
    project_dir: Path,
    candidates: Dict[str, List[int]],
    fail_summary: str = "Some tests failed; lines below were executed by failing tests or have static issues.",
    context_radius: int = 5,
) -> Tuple[Dict[str, Dict[int, float]], Dict[str, Dict[int, str]]]:
    """
    Ask Gemini to assign suspicion to candidate lines.
    Returns: (scores, reasons)
      scores : {file: {line: float(0..1)}}
      reasons: {file: {line: str}}
    """
    model = _maybe_setup()
    if model is None or not candidates:
        return {}, {}

    scores, reasons = {}, {}

    # If a BUGREPORT.md exists in project_dir, prefer its content as fail_summary
    bugreport_path = Path(project_dir) / "BUGREPORT.md"
    if bugreport_path.exists():
        try:
            bug_text = bugreport_path.read_text(encoding="utf-8", errors="ignore").strip()
            if bug_text:
                fail_summary = bug_text[:4000]
        except Exception:
            pass

    for fpath, lines in candidates.items():
        if not lines:
            continue
        p = Path(fpath)
        # Build small context window around min..max of lines
        start = max(1, min(lines) - context_radius)
        end   = max(lines) + context_radius
        context = _read_lines(p, start, end)

        prompt = USER_TEMPLATE.format(
            proj=str(project_dir),
            fail_summary=fail_summary,
            file=str(fpath),
            lines=sorted(set(lines)),
            context=context
        )

        try:
            resp = model.generate_content([SYSTEM_HINT, prompt])
            txt = (resp.text or "").strip()
            # Gemini tends to output JSON cleanly; quick-and-safe parse:
            import json, re
            # extract first JSON array if the model adds prose
            m = re.search(r"\[[\s\S]*\]", txt)
            data = json.loads(m.group(0)) if m else []
        except Exception:
            data = []

        for item in data:
            try:
                ln = int(item.get("line"))
                sc = float(item.get("suspicion", 0.0))
                rs = str(item.get("reason", "")).strip()
            except Exception:
                continue
            scores.setdefault(fpath, {})[ln] = max(0.0, min(1.0, sc))
            reasons.setdefault(fpath, {})[ln] = rs or "llm_flag"

    return scores, reasons
