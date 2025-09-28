import subprocess, sys, json
from pathlib import Path
import xml.etree.ElementTree as ET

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
