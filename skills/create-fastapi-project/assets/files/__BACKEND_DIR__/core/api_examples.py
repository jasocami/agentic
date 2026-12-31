from typing import Any


Examples = dict[str, dict[str, Any]]


def response_examples(status_code: int, examples: Examples) -> dict[int | str, dict[str, Any]]:
    """Declare named examples for a success response, in the same shape `error_responses` uses.

    FastAPI merges them into the schema it builds from `response_model`.
    """
    return {status_code: {"content": {"application/json": {"examples": examples}}}}
