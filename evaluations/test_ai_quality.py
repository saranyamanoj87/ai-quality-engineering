
import json
import pytest
import requests

from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
from evaluations.ollama_evaluator import get_evaluator

# Load golden dataset
with open("test_data/golden_dataset.json", "r") as file:
        dataset = json.load(file)

@pytest.mark.parametrize("test_case",dataset)
def test_answer_relevancy(test_case):

    # Call FastAPI
    api_response = requests.post(
        "http://127.0.0.1:8000/shopping-recommendations",
        json={
            "inventory": test_case["inventory"],
            "question": test_case["question"]
        },
        timeout=150
    )

    api_response.raise_for_status()

    actual_output = api_response.json()["recommendations"]

    # Create LLM test case
    evaluation_case = LLMTestCase(
        input=test_case["question"],
        actual_output=actual_output
    )

    # Configure evaluator
    evaluator = get_evaluator()

    # Configure evaluation metric
    relevancy_metric = AnswerRelevancyMetric(
        threshold=0.7,
        model=evaluator,
        include_reason=True
    )

    # Perform evaluation
    relevancy_metric.measure(evaluation_case)

    # Display results
    print("Scenario:", test_case["scenario"])
    print("Question:", test_case["question"])
    print("Actual output:", actual_output)
    print("Score:", relevancy_metric.score)
    print("Reason:", relevancy_metric.reason)
    print("Passed:", relevancy_metric.is_successful())

    # Validate evaluation result
    assert relevancy_metric.is_successful(), relevancy_metric.reason

