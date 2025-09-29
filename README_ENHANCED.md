# BugLoc MVP (Simplified Multi‑Signal Bug Localization)

An explainable bug localization workflow that ranks suspicious lines by combining:
- Test coverage of failing tests
- Static analysis (Pylint per‑line weights)
- Lightweight AST context (function/class entry boosts)
- SBFL‑lite heuristic (coverage + lint)
- Optional LLM scoring using a bug report

## 🚀 Features

### Core Workflow (Single Graph)
- Test Reviewer: pytest + coverage → executed lines
- Source Code Reviewer: Pylint JSON → line weights
- AST Node: compact AST summary (functions/classes/imports)
- SBFL Node: heuristic suspiciousness from coverage + lint
- LLM Reviewer: uses bug report to score candidate lines
- Ranker: weighted merge → ranked lines with reasons

### Capabilities
- Combines orthogonal signals → fewer false positives
- Uses `BUGREPORT.md` automatically if present
- LLM (Gemini) optional: disabled if `GEMINI_API_KEY` not set
- Minimal dependencies; works out‑of‑the‑box with pytest+coverage and pylint

## 📁 Project Structure

```
bugloc-mvp/
├── app/
│   ├── agents.py      # Nodes: test, lint, ast, sbfl, llm, ranker
│   ├── graph.py       # LangGraph wiring of the nodes
│   ├── llm.py         # Gemini integration + BUGREPORT.md loading
│   ├── scoring.py     # Weighted merge of signals
│   └── utils.py       # Pytest+coverage, pylint JSON, AST & SBFL‑lite helpers
├── sample_project/
│   ├── calculator.py  # arithmetic (contains the intentional div-by-zero bug)
│   ├── string_ops.py
│   ├── io_utils.py
│   ├── services.py
│   ├── test_calculator.py
│   ├── test_services.py
│   └── BUGREPORT.md   # bug report used by LLM automatically
├── requirements.txt
└── README_ENHANCED.md
```

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd bugloc-mvp
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (optional):
   ```bash
   export GEMINI_API_KEY="your-api-key-here"
   ```

## 🚀 Usage

### Quick run on the sample project
```bash
python -m app.graph
```

### Programmatic
```bash
python - <<'PY'
from app.graph import build_graph
app = build_graph()
result = app.invoke({"project_dir": "sample_project"})
print("Top 10:")
for f, ln, sc, why in result["ranked"][:10]:
    print(f"{sc:6.2f}  {f}:{ln}  <- {', '.join(why)}")
PY
```

### Inputs
- Required: `project_dir` (path to the codebase)
- Optional: `BUGREPORT.md` in the project root
  - `app/llm.py` auto‑loads `BUGREPORT.md` and feeds it to the LLM as a failure summary

## 🔧 Behavior
- If `GEMINI_API_KEY` is not set, the LLM step is skipped gracefully
- Without `BUGREPORT.md`, a generic failure summary is used
- Output is a ranked list: `(file, line, score, reasons)`

### Communication Configuration

```python
# Set up custom communication subscriptions
communication_hub = workflow_manager.communication_hub

# Subscribe agents to specific message types
communication_hub.subscribe("ranking_agent", ["all_results", "ranking_complete"])
```

## 📊 Output
Example top‑N lines printed by the quick run show scores and reasons like `covered_by_failing_tests`, `pylint+N`, `sbfl:x.xx`, `ast:func_entry`, and `llm:...`.

## 🧪 Testing
Run on the sample project:
```bash
python -m coverage run -m pytest -q
python -m coverage xml
```
Expected: `calculator.py:div` appears near the top in the app’s ranking with reasons including coverage, sbfl, and an LLM reason referencing division by zero.

## 🔍 Nodes in `app/agents.py`
- test_reviewer: run tests + coverage, collect executed lines
- source_code_reviewer: run pylint, compute per‑line weights
- ast_node: build compact AST summary per file
- sbfl_node: compute SBFL‑lite suspiciousness per executed line
- llm_reviewer_node: score candidates using BUGREPORT.md (if available)
- ranker_node: merge all signals via `app/scoring.py`

## 🔄 Workflow
START → test_reviewer → source_code_reviewer → ast → sbfl → llm_reviewer → ranker → END

## 🚀 Performance
- Lightweight; runs on small/medium projects quickly
- Signal combination reduces false positives

## 🔧 Extending the System
- Tune weights in `app/scoring.py`
- Add more static tools by enriching `utils.run_pylint_json` or adding new linters

## 📈 Debugging tips
- If tests don’t run, try `python -m coverage run -m pytest -q` then `python -m coverage xml`
- If pylint is noisy, adjust weights in `app/scoring.py`
- If LLM is disabled, results still combine coverage + pylint + ast + sbfl

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**
3. **Add your enhancements**
4. **Test thoroughly**
5. **Submit a pull request**

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments
- **LangGraph** for workflow composition
- **Google Gemini** for optional LLM scoring
- **Pylint** and **coverage.py** for static + dynamic signals

## 📞 Support

For questions, issues, or contributions:
- **Issues**: Create an issue on GitHub
- **Discussions**: Use GitHub Discussions
- **Documentation**: Check the inline documentation

---

**BugLoc MVP** — Multi‑signal, explainable bug localization.
