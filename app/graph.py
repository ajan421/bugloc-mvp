from langgraph.graph import StateGraph, START, END
from .agents import (
    State,
    test_reviewer_node,
    source_code_reviewer_node,
    ast_node,
    sbfl_node,
    llm_reviewer_node,
    ranker_node
)

def build_graph():
    graph = StateGraph(State)
    graph.add_node("test_reviewer", test_reviewer_node)
    graph.add_node("source_code_reviewer", source_code_reviewer_node)
    graph.add_node("ast", ast_node)
    graph.add_node("sbfl", sbfl_node)
    graph.add_node("llm_reviewer", llm_reviewer_node)
    graph.add_node("ranker", ranker_node)

    graph.add_edge(START, "test_reviewer")
    graph.add_edge("test_reviewer", "source_code_reviewer")
    graph.add_edge("source_code_reviewer", "ast")
    graph.add_edge("ast", "sbfl")
    graph.add_edge("sbfl", "llm_reviewer")
    graph.add_edge("llm_reviewer", "ranker")
    graph.add_edge("ranker", END)
    return graph.compile()

if __name__ == "__main__":
    app = build_graph()
    # default to the toy sample; swap to your dataset path when ready
    result = app.invoke({"project_dir": "sample_project"})
    print("\nSuspicious Lines (top 10):")
    for f, ln, sc, why in result["ranked"][:10]:
        print(f"{sc:>6.2f}  {f}:{ln}  \u2190 {', '.join(why)}")
