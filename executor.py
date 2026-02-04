import importlib

class Executor:
    def run(self, tool_key, tool_metadata, data):
        module = importlib.import_module(tool_metadata["executor"])
        return module.run(data)
