from models import EvaluationResult
from scoring import score


class Evaluator:

    def __init__(self, endpoint):

        self.endpoint = endpoint

    def evaluate(self, test_case):

        try:

            response = self.endpoint.query(
                test_case.input
            )

            similarity = score(
                test_case.expected,
                response
            )

            return EvaluationResult(
                id=test_case.id,
                expected=test_case.expected,
                actual=response,
                score=similarity,
                passed=similarity >= 0.8
            )

        except Exception as e:

            return EvaluationResult(
                id=test_case.id,
                expected=test_case.expected,
                actual="",
                score=0,
                passed=False,
                error=str(e)
            )