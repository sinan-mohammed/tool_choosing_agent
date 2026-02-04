TOOLS = {
    "vader": {
        "name": "NLTK VADER",
        "accuracy": 0.70,
        "speed": 0.9,
        "resource": 0.9,
        "interpretability": 0.8,
        "dataset_limit": 20000,
        "offline": True,
        "executor": "tools.vader_tool"
    },

    # TRANSFORMER TOOL TEMPORARILY DISABLED
    # Reason:
    # - Avoid long model download and torch initialization on Windows
    # - Decision engine remains unchanged
    # - Can be re-enabled when high-accuracy constraints are required

    # "hf_transformer": {
    #     "name": "HuggingFace Transformer",
    #     "accuracy": 0.9,
    #     "speed": 0.4,
    #     "resource": 0.4,
    #     "interpretability": 0.3,
    #     "dataset_limit": 100000,
    #     "offline": True,
    #     "executor": "tools.hf_transformer_tool"
    # },

    "rule_based": {
        "name": "Rule-Based NLP",
        "accuracy": 0.5,
        "speed": 0.95,
        "resource": 0.95,
        "interpretability": 0.95,
        "dataset_limit": 5000,
        "offline": True,
        "executor": "tools.rule_based_tool"
    }
}
