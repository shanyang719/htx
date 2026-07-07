import json
from models import TestCase


def load_test_cases(path):
    test_cases = []
    input_errors = []

    with open(path) as f:
        for line_num, line in enumerate(f, start=1):

            try:
                data = json.loads(line)

                required = {"id", "input", "expected"}
                missing = required - data.keys()

                if missing:
                    input_errors.append(
                        f"Line {line_num}: Missing required fields: {', '.join(sorted(missing))}"
                    )
                    continue

                test_cases.append(TestCase(**data))

            except json.JSONDecodeError:
                input_errors.append(
                    f"Line {line_num}: Malformed JSON"
                )

            except Exception as e:
                input_errors.append(
                    f"Line {line_num}: {e}"
                )

    return test_cases, input_errors