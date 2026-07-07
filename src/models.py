from dataclasses import dataclass


@dataclass
class TestCase:
    id: str
    input: str
    expected: str


@dataclass
class EvaluationResult:
    id: str
    expected: str
    actual: str
    score: float
    passed: bool
    error: str | None = None