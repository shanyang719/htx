import json
import os


def generate_report(results, input_errors):

    total = len(results)

    passed = sum(r.passed for r in results)

    errors = sum(r.error is not None for r in results)

    failed = sum(
        (not r.passed) and (r.error is None)
        for r in results
    )

    successful = total - errors

    average = (
        sum(r.score for r in results if r.error is None)
        / successful
        if successful > 0 else 0
    )

    report = {
        "valid_tests": total,
        "malformed_tests": len(input_errors),
        "passed": passed,
        "failed": failed,
        "endpoint_errors": errors,
        "model_pass_rate":
            round(passed / successful, 2)
            if successful else 0,
        "average_score": round(average, 2),
        "input_errors": input_errors,
        "results": [
            r.__dict__
            for r in results
        ]
    }

    print(json.dumps(report, indent=2))

    os.makedirs("reports", exist_ok=True)

    with open("reports/report.json", "w") as f:
        json.dump(report, f, indent=2)