from deepeval.models import OllamaModel


def get_evaluator():

    evaluator = OllamaModel(
        model="qwen3:1.7b",
        base_url="http://localhost:11434",
        temperature=0
    )

    return evaluator