
import json
import pytest
import requests

from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
from evaluations.ollama_evaluator import get_evaluator
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCaseParams

# Load golden dataset
with open("test_data/golden_dataset.json", "r") as file:
        dataset = json.load(file)
        

@pytest.mark.parametrize("test_case",[dataset[0]])
def test_answer_relevancy(test_case):

    

    # Create LLM test case
    evaluation_case = LLMTestCase(
        input=test_case["question"],
        actual_output="The weather is sunny"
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
    print("Actual output:", "You should buy eggs.")
    print("Score:", relevancy_metric.score)
    print("Reason:", relevancy_metric.reason)
    print("Passed:", relevancy_metric.is_successful())

    # Validate evaluation result
    assert relevancy_metric.is_successful(), relevancy_metric.reason
##################################
@pytest.mark.parametrize("test_case",[dataset[1]])
def test_geval_correctness(test_case):

    # Configure evaluator
    evaluator = get_evaluator()

    metric = GEval(
    name="Recommendation Correctness",
    evaluation_steps=(
    "Identify all the products recommended for purchase.",

    "Find the quantity of the recommended product "
    "in the user's household inventory.",

    "Determine whether the quantity is zero, "
    "which means the user needs to buy the product.",

    "Assign a high score if the quantity is zero "
    "and a low score if the quantity is greater than zero."
),
    evaluation_params=[
        LLMTestCaseParams.INPUT,
        LLMTestCaseParams.ACTUAL_OUTPUT
    ],
    threshold=0.7,
    model=evaluator
)
    geval_test_case = LLMTestCase(
        input=f"Inventory: {test_case['inventory']}\nQuestion: {test_case['question']}",
        actual_output="You should buy eggs."
    ) 
    metric.measure(geval_test_case)

    print("Score:", metric.score)
    print("Reason:", metric.reason)
    print("Passed:", metric.is_successful())
    print("steps:",metric.evaluation_steps)

    assert metric.is_successful(), metric.reason

def validate_recommendation(inventory, product):
    
    # Loop through inventory
    for item in inventory:
        if item["product"]==product:
           if item["quantity"]==0:
                return True
           else:
                return False
    return False

@pytest.mark.parametrize("test_case",dataset)
def test_validate_recommendation(test_case):
    inventory=test_case["inventory"]
    
    assert validate_recommendation(inventory,"Rice") is True
