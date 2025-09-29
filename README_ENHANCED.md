# Enhanced BugLoc Multi-Agent System

A comprehensive multi-agent framework for automated bug localization using advanced techniques including Spectrum-Based Fault Localization (SBFL), Abstract Syntax Tree (AST) analysis, static code analysis, and AI-powered pattern recognition.

## 🚀 Features

### Multi-Agent Architecture
- **Test Reviewer Agent**: Comprehensive test execution and failure analysis
- **Source Code Reviewer Agent**: Multi-tool static analysis (Pylint, Bandit, MyPy)
- **SBFL Agent**: Spectrum-Based Fault Localization with multiple algorithms
- **AST Analysis Agent**: Abstract syntax tree analysis and complexity metrics
- **Coverage Analysis Agent**: Detailed coverage analysis (line, branch, function)
- **Knowledge Graph Agent**: Historical bug pattern recognition
- **Ranking Agent**: Advanced scoring and ranking algorithms

### Advanced Capabilities
- **Parallel Agent Execution**: Efficient workflow orchestration
- **Inter-Agent Communication**: Real-time message passing between agents
- **Historical Pattern Learning**: Leverages past bug patterns for better detection
- **Multiple SBFL Algorithms**: Tarantula, Ochiai, Jaccard, and more
- **Comprehensive Static Analysis**: Security, type checking, and code quality
- **AI-Powered Analysis**: Integration with Google Gemini for intelligent bug detection

## 📁 Project Structure

```
bugloc-mvp/
├── app/
│   ├── agent_base.py              # Base agent class and communication protocol
│   ├── enhanced_agents.py          # Enhanced agent implementations
│   ├── sbfl_agent.py              # Spectrum-Based Fault Localization agent
│   ├── ast_agent.py               # AST analysis agent
│   ├── coverage_agent.py          # Enhanced coverage analysis agent
│   ├── knowledge_graph_agent.py   # Knowledge graph agent for historical patterns
│   ├── ranking_agent.py           # Advanced ranking agent
│   ├── communication_hub.py       # Inter-agent communication system
│   ├── enhanced_graph.py          # Enhanced workflow orchestration
│   ├── main.py                    # Main entry point
│   ├── agents.py                  # Original agents (legacy)
│   ├── graph.py                   # Original graph (legacy)
│   ├── llm.py                     # LLM integration
│   ├── scoring.py                 # Scoring algorithms
│   └── utils.py                   # Utility functions
├── sample_project/                # Sample project for testing
├── requirements.txt               # Enhanced dependencies
└── README_ENHANCED.md            # This file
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

### Basic Usage

```bash
# Run enhanced workflow on a project
python -m app.main sample_project

# Save results to file
python -m app.main sample_project -o results.json

# Verbose logging
python -m app.main sample_project -v
```

### Programmatic Usage

```python
import asyncio
from app.enhanced_graph import EnhancedWorkflowManager
from app.enhanced_agents import EnhancedState

async def analyze_project(project_dir: str):
    # Initialize workflow manager
    workflow_manager = EnhancedWorkflowManager()
    
    # Create initial state
    initial_state: EnhancedState = {
        "project_dir": project_dir,
        "project_name": "my_project",
        "language": "python"
    }
    
    # Execute workflow
    result = await workflow_manager.execute_workflow(initial_state)
    
    # Access results
    suspicious_lines = result.get("ranked_suspicious_lines", [])
    recommendations = result.get("recommendations", [])
    
    return result

# Run analysis
result = asyncio.run(analyze_project("path/to/project"))
```

## 🔧 Configuration

### Agent Configuration

Each agent can be configured through the `EnhancedWorkflowManager`:

```python
# Customize agent behavior
workflow_manager = EnhancedWorkflowManager()

# Access individual agents
test_agent = workflow_manager.agents["test_reviewer"]
sbfl_agent = workflow_manager.agents["sbfl_agent"]

# Configure agent parameters
sbfl_agent.algorithm = "ochiai"  # or "tarantula", "jaccard"
```

### Communication Configuration

```python
# Set up custom communication subscriptions
communication_hub = workflow_manager.communication_hub

# Subscribe agents to specific message types
communication_hub.subscribe("ranking_agent", ["all_results", "ranking_complete"])
```

## 📊 Output Format

The enhanced system provides comprehensive output:

```json
{
  "workflow_status": {
    "total_agents": 7,
    "completed_agents": 7,
    "error_agents": 0,
    "workflow_progress": 1.0
  },
  "agent_results": {
    "test_reviewer": {
      "status": "completed",
      "confidence": 0.9,
      "execution_time": 2.5
    }
  },
  "ranked_suspicious_lines": [
    ["file.py", 42, 0.85, ["sbfl:0.82", "historical_pattern:division_operation"]]
  ],
  "recommendations": [
    "Priority 1: Check line 42 in calculator.py - high SBFL score (0.850) suggests bug likelihood"
  ]
}
```

## 🧪 Testing

Run the enhanced system on the sample project:

```bash
# Test with sample project
python -m app.main sample_project -v

# Expected output: Should identify the division by zero bug in calculator.py
```

## 🔍 Agent Details

### Test Reviewer Agent
- **Purpose**: Comprehensive test execution and failure analysis
- **Dependencies**: None
- **Output**: Test results, coverage data, failing tests
- **Confidence**: 0.9

### Source Code Reviewer Agent
- **Purpose**: Multi-tool static analysis
- **Dependencies**: Test Reviewer Agent
- **Tools**: Pylint, Bandit, MyPy, Flake8
- **Output**: Static analysis results, combined analysis
- **Confidence**: 0.85

### SBFL Agent
- **Purpose**: Spectrum-Based Fault Localization
- **Dependencies**: Test Reviewer Agent, Source Code Reviewer Agent
- **Algorithms**: Tarantula, Ochiai, Jaccard
- **Output**: SBFL scores, suspicious statements
- **Confidence**: 0.8

### AST Analysis Agent
- **Purpose**: Abstract syntax tree analysis
- **Dependencies**: Source Code Reviewer Agent
- **Analysis**: Complexity metrics, dependency graphs, suspicious patterns
- **Output**: AST analysis, code complexity, dependency graph
- **Confidence**: 0.75

### Coverage Analysis Agent
- **Purpose**: Detailed coverage analysis
- **Dependencies**: Test Reviewer Agent
- **Analysis**: Line, branch, and function coverage
- **Output**: Coverage metrics, uncovered lines
- **Confidence**: 0.9

### Knowledge Graph Agent
- **Purpose**: Historical bug pattern recognition
- **Dependencies**: AST Analysis Agent, SBFL Agent
- **Analysis**: Historical bugs, similar patterns, bug categorization
- **Output**: Historical patterns, similar patterns, bug patterns
- **Confidence**: 0.7

### Ranking Agent
- **Purpose**: Advanced scoring and ranking
- **Dependencies**: All other agents
- **Algorithm**: Multi-signal ranking with weighted scores
- **Output**: Final rankings, recommendations, confidence scores
- **Confidence**: 0.95

## 🔄 Workflow

```mermaid
graph TD
    A[Test Reviewer Agent] --> B[Source Code Reviewer Agent]
    A --> C[Coverage Analysis Agent]
    B --> D[SBFL Agent]
    B --> E[AST Analysis Agent]
    D --> F[Knowledge Graph Agent]
    E --> F
    F --> G[Ranking Agent]
    C --> G
    G --> H[Final Results]
```

## 🚀 Performance

- **Parallel Execution**: Agents run in parallel where possible
- **Efficient Communication**: Real-time message passing
- **Scalable Architecture**: Easy to add new agents
- **Resource Management**: Thread pool for concurrent execution

## 🔧 Extending the System

### Adding New Agents

```python
from app.agent_base import AgentBase, AgentResult, AgentStatus

class CustomAgent(AgentBase):
    def __init__(self):
        super().__init__("custom_agent", ["dependency_agent"])
    
    def get_required_data(self) -> List[str]:
        return ["required_data_key"]
    
    async def execute(self, state: Dict[str, Any]) -> AgentResult:
        # Custom agent logic
        return AgentResult(
            agent_name=self.name,
            status=AgentStatus.COMPLETED,
            data={"custom_result": "value"},
            confidence=0.8,
            execution_time=1.0
        )
```

### Custom Scoring Algorithms

```python
# Add custom scoring in ranking_agent.py
def _custom_scoring_algorithm(self, data):
    # Implement custom scoring logic
    return custom_score
```

## 📈 Monitoring and Debugging

### Logging
- **Workflow Logs**: `bugloc_workflow.log`
- **Agent Logs**: Individual agent logging
- **Communication Logs**: Inter-agent message tracking

### Debugging
```python
# Enable verbose logging
logging.getLogger().setLevel(logging.DEBUG)

# Check agent status
status = workflow_manager.get_workflow_status(state)
print(f"Workflow progress: {status['workflow_progress']:.2%}")
```

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**
3. **Add your enhancements**
4. **Test thoroughly**
5. **Submit a pull request**

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **LangGraph**: For workflow orchestration
- **Google Gemini**: For AI-powered analysis
- **Pylint, Bandit, MyPy**: For static analysis
- **Coverage.py**: For test coverage analysis
- **NetworkX**: For graph analysis

## 📞 Support

For questions, issues, or contributions:
- **Issues**: Create an issue on GitHub
- **Discussions**: Use GitHub Discussions
- **Documentation**: Check the inline documentation

---

**Enhanced BugLoc Multi-Agent System** - Advanced bug localization through intelligent multi-agent collaboration.
