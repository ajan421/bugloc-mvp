import subprocess, sys, json
from pathlib import Path
import xml.etree.ElementTree as ET
import ast
from typing import Dict, Any, List

def run_pytest_with_coverage(project_dir: Path) -> Path:
    project_dir = project_dir.resolve()
    subprocess.run([sys.executable, "-m", "coverage", "run", "-m", "pytest", "-q"],
                   check=False, cwd=project_dir)
    subprocess.run([sys.executable, "-m", "coverage", "xml"], check=True, cwd=project_dir)
    return project_dir / "coverage.xml"

def parse_coverage_xml(coverage_xml: Path):
    tree = ET.parse(str(coverage_xml))
    root = tree.getroot()
    executed = {}
    for cls in root.findall(".//class"):
        filename = cls.get("filename")
        if not filename:
            continue
        lines = set()
        for line in cls.findall("./lines/line"):
            if int(line.get("hits", "0")) > 0:
                lines.add(int(line.get("number")))
        if lines:
            executed[filename] = lines
    return executed

def run_pylint_json(target_dir: Path):
    cmd = ["pylint", "--output-format=json", str(target_dir)]
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=target_dir)
    out = proc.stdout.strip()
    try:
        return json.loads(out) if out else []
    except json.JSONDecodeError:
        return []

def pylint_line_scores(diagnostics):
    sev_weight = {"fatal":4, "error":3, "warning":2, "refactor":1, "convention":1, "info":1}
    file_to_lines = {}
    for d in diagnostics:
        path = d.get("path") or d.get("abspath") or d.get("filename")
        line = d.get("line")
        if not (path and line):
            continue
        w = sev_weight.get(d.get("type","warning"), 1)
        file_to_lines.setdefault(path, {}).setdefault(int(line), 0)
        file_to_lines[path][int(line)] += w
    return file_to_lines

# -------------------------
# AST parsing helpers
# -------------------------
def parse_project_ast(project_dir: Path) -> Dict[str, Any]:
    """
    Parse Python files under project_dir and return a minimal AST summary per file.
    Output format: { file: {"functions": [{name, line}], "classes": [{name, line}], "imports": [line] } }
    """
    project_dir = project_dir.resolve()
    ast_info: Dict[str, Any] = {}
    for py_file in project_dir.rglob("*.py"):
        try:
            src = py_file.read_text(encoding="utf-8", errors="ignore")
            tree = ast.parse(src)
        except Exception:
            continue
        file_info: Dict[str, Any] = {"functions": [], "classes": [], "imports": []}
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                file_info["functions"].append({"name": node.name, "line": getattr(node, "lineno", 1)})
            elif isinstance(node, ast.ClassDef):
                file_info["classes"].append({"name": node.name, "line": getattr(node, "lineno", 1)})
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                file_info["imports"].append(getattr(node, "lineno", 1))
        ast_info[str(py_file)] = file_info
    return ast_info

# -------------------------
# Simple SBFL-style scoring
# -------------------------
def sbfl_basic_scores(
    coverage_exec: Dict[str, set],
    pylint_scores: Dict[str, Dict[int, int]],
) -> Dict[str, Dict[int, float]]:
    """
    Compute a simple suspiciousness estimate per executed line by combining:
    - Test execution (coverage-executed lines get a base prior)
    - Static issues on nearby lines (boost)
    This is a lightweight stand-in for full SBFL requiring per-test spectra.
    """
    scores: Dict[str, Dict[int, float]] = {}
    base_prior = 0.4
    lint_boost_per_weight = 0.1
    for fpath, lines in (coverage_exec or {}).items():
        for ln in lines:
            scores.setdefault(fpath, {})[ln] = scores.get(fpath, {}).get(ln, 0.0) + base_prior
            # Add boost if pylint flags exist on the same line
            lint_for_file = (pylint_scores or {}).get(fpath, {})
            if ln in lint_for_file:
                scores[fpath][ln] += lint_boost_per_weight * float(lint_for_file[ln])
    return scores
