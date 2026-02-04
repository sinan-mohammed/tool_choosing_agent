from agent import ToolChoosingAgent
from executor import Executor

if __name__ == "__main__":
    task = "Analyze sentiment from 5,000 user reviews"
    dataset_size = 5000

    sample_data = [
        "I love this product",
        "Worst experience ever",
        "It was okay, not great"
    ] * 1667

    agent = ToolChoosingAgent()
    tool_key, tool_meta = agent.analyze_task(task, dataset_size)

    executor = Executor()
    results = executor.run(tool_key, tool_meta, sample_data)

    print(f"Executed using: {tool_meta['name']}")
    print("Sample output:", results[:2])
