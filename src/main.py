from endpoint import MockEndpoint
from evaluator import Evaluator
from reporter import generate_report
from utils import load_test_cases


def main():

    endpoint = MockEndpoint()
    evaluator = Evaluator(endpoint)

    test_cases, input_errors = load_test_cases(
        "data/test_cases.jsonl"
    )

    results = [
        evaluator.evaluate(tc)
        for tc in test_cases
    ]

    generate_report(results, input_errors)


if __name__ == "__main__":
    main()