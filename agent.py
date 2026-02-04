from tool_registry import TOOLS
from decision_engine import DecisionEngine
from logger import log_decision

class ToolChoosingAgent:
    def __init__(self):
        self.engine = DecisionEngine()

    def analyze_task(self, task_description, dataset_size):
        ranked = self.engine.rank_tools(TOOLS, dataset_size)
        best_tool_key = next(iter(ranked))
        best_tool = TOOLS[best_tool_key]

        justification = {
            "task": task_description,
            "dataset_size": dataset_size,
            "tool_scores": ranked,
            "selected_tool": best_tool["name"],
            "reason": "Best weighted score considering accuracy, speed, resources, and interpretability"
        }

        log_decision(justification)
        return best_tool_key, best_tool
