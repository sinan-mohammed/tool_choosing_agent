import yaml

class DecisionEngine:
    def __init__(self, config_path="config.yaml"):
        with open(config_path) as f:
            self.config = yaml.safe_load(f)

    def score_tool(self, tool, dataset_size):
        if dataset_size > tool["dataset_limit"]:
            return 0

        weights = self.config["weights"]

        score = (
            tool["accuracy"] * weights["accuracy"] +
            tool["speed"] * weights["speed"] +
            tool["resource"] * weights["resource"] +
            tool["interpretability"] * weights["interpretability"]
        )
        return round(score, 3)

    def rank_tools(self, tools, dataset_size):
        scores = {}
        for key, tool in tools.items():
            scores[key] = self.score_tool(tool, dataset_size)
        return dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))
