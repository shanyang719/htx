# Option 1: Lightweight LLM Evaluation Harness

## Overview

This project implements a light weight LLM evaluation harness for testing an LLM endpoint. An mock endpoint (endpoint.py)is used to simulate an LLM.

What it does:

1. Loads the test input and expected answer from testcase
2. Fetches the response for each input from endpoint
3. Scores the response against expected answer
4. Produces a structured evaluation report with errors raised

The testcases includes malformed inputs, 10% chance of timeout and incorrect response.

## Design

- **Endpoint** – Retrieves responses from the mock (or future real) LLM endpoint.
- **Evaluator** – Coordinates the evaluation workflow by querying the endpoint, scoring responses, and handling errors.
- **Scoring** – Computes similarity between expected and actual responses using deterministic string matching heuristics.
- **Reporter** – Generates a structured summary and saves the evaluation results.
- **Utilities** – Loads and validates JSONL test cases.

## How to run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the evaluation

```bash
python src/main.py
```

The evaluation summary will be printed to the console and a JSON report will be saved to:

```
reports/report.json
```

## Future improvements

I would replace the mock endpoint with a LLM API. I would also record latency metrics. To improve the quality of answers, I would include a database and rules on how to read the data for each type of question.
