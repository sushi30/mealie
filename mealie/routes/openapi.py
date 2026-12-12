from copy import deepcopy
from typing import Any


def to_openapi_30(native: dict[str, Any]) -> dict[str, Any]:
    """Convert the OpenAPI features that FastAPI and Pydantic emit for Mealie."""
    document = deepcopy(native)
    document["openapi"] = "3.0.3"
    for schema in document.get("components", {}).get("schemas", {}).values():
        _convert_schema(schema)
    _convert_inline_schemas(document["paths"])
    return document


def _convert_inline_schemas(value: Any) -> None:
    if isinstance(value, dict):
        if "itemSchema" in value:
            item_schema = value.pop("itemSchema")
            _convert_schema(item_schema)
            value["x-item-schema"] = item_schema
        for key, child in value.items():
            if key == "schema":
                _convert_schema(child)
            elif key not in ("example", "examples") and not key.startswith("x-"):
                _convert_inline_schemas(child)
    elif isinstance(value, list):
        for child in value:
            _convert_inline_schemas(child)


def _convert_schema(schema: dict[str, Any]) -> None:
    for key in ("allOf", "anyOf", "oneOf"):
        for child in schema.get(key, []):
            _convert_schema(child)
    for key in ("items", "not", "additionalProperties"):
        if isinstance(child := schema.get(key), dict):
            _convert_schema(child)
    for child in schema.get("properties", {}).values():
        _convert_schema(child)

    if "$ref" in schema and len(schema) > 1:
        schema.setdefault("allOf", []).append({"$ref": schema.pop("$ref")})
    if schema.get("type") == "null":
        del schema["type"]
        schema["enum"] = [None]
    if schema.get("type") == "string" and schema.get("contentMediaType") == "application/octet-stream":
        del schema["contentMediaType"]
        schema["format"] = "binary"

    # Boolean exclusive bounds in OpenAPI 3.0 produce invalid MCP JSON Schema.
    for exclusive, inclusive, inverse in (
        ("exclusiveMinimum", "minimum", "maximum"),
        ("exclusiveMaximum", "maximum", "minimum"),
    ):
        if exclusive in schema:
            bound = schema.pop(exclusive)
            schema.setdefault(inclusive, bound)
            restriction = {"type": "number", inverse: bound}
            if "not" in schema:
                schema.setdefault("allOf", []).append({"not": restriction})
            else:
                schema["not"] = restriction
