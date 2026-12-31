from typing import Any, get_args, get_origin

import pytest
from fastapi.routing import APIRoute, iter_route_contexts
from pydantic import BaseModel

from config.main import app
from core.api_examples import Examples
# [example-imports]


EXAMPLES_BY_SCHEMA: list[tuple[Examples, type[BaseModel], bool]] = [
    # (examples, schema, is_list)
    # [examples]
]


def operations() -> list[tuple[str, str, dict[str, Any]]]:
    return [
        (method.upper(), path, operation)
        for path, item in app.openapi()["paths"].items()
        for method, operation in item.items()
    ]


@pytest.mark.parametrize(("examples", "schema", "is_list"), EXAMPLES_BY_SCHEMA)
def test_every_example_is_valid_for_its_schema(examples: Examples, schema: type[BaseModel], is_list: bool) -> None:
    for example in examples.values():
        values = example["value"] if is_list else [example["value"]]
        for value in values:
            schema.model_validate(value)


def test_every_request_body_has_examples() -> None:
    for method, path, operation in operations():
        if "requestBody" in operation:
            content = operation["requestBody"]["content"]["application/json"]
            assert content.get("examples"), f"{method} {path} has no request examples"


def test_every_success_response_with_a_body_has_examples_next_to_its_schema() -> None:
    for method, path, operation in operations():
        for status_code, response in operation["responses"].items():
            if not status_code.startswith("2") or status_code == "204":
                continue
            content = response["content"]["application/json"]
            assert content.get("examples"), f"{method} {path} {status_code} has no response examples"
            assert content.get("schema"), f"{method} {path} {status_code} lost its response schema"


def test_every_route_links_the_examples_of_its_own_schema() -> None:
    # Keyed by id(), because two sets with the same content can belong to different schemas.
    registered = {id(examples): (schema, is_list) for examples, schema, is_list in EXAMPLES_BY_SCHEMA}

    for route in iter_route_contexts(app.routes):
        if not isinstance(route.original_route, APIRoute):
            continue
        if route.body_field is not None:
            body = route.body_field.field_info
            linked = registered.get(id(body.openapi_examples))
            assert linked == (body.annotation, False), f"{route.name} links the wrong request examples"
        is_list = get_origin(route.response_model) is list
        schema = get_args(route.response_model)[0] if is_list else route.response_model
        # /health returns a plain dict with inline examples, so it has no schema to compare.
        if isinstance(schema, type) and issubclass(schema, BaseModel):
            response = route.responses[route.status_code or 200]
            linked = registered.get(id(response["content"]["application/json"]["examples"]))
            assert linked == (schema, is_list), f"{route.name} links the wrong response examples"
