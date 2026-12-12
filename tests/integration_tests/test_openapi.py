from fastapi.testclient import TestClient

from mealie.schema.household.household import HouseholdRecipeSummary
from mealie.schema.recipe.recipe import RecipeOut, RecipeSummary


def test_openapi_returns_json(api_client: TestClient):
    response = api_client.get("openapi.json")
    assert response.status_code == 200


def test_openapi_30_preserves_operations(api_client: TestClient) -> None:
    native = api_client.get("/openapi.json").json()
    response = api_client.get("/openapi-3.0.json")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    compatible = response.json()
    assert compatible["openapi"] == "3.0.3"

    assert compatible["paths"].keys() == native["paths"].keys()
    assert "/openapi-3.0.json" not in compatible["paths"]
    for path, methods in native["paths"].items():
        assert compatible["paths"][path].keys() == methods.keys()
        for method, operation in methods.items():
            converted = compatible["paths"][path][method]
            assert converted["operationId"] == operation["operationId"]
            assert converted.get("security") == operation.get("security")
    assert compatible["components"]["securitySchemes"] == native["components"]["securitySchemes"]

    assert native["openapi"] == "3.1.0"
    assert api_client.get("/openapi.json").json() == native


def test_openapi_30_converts_mealie_schema_features(api_client: TestClient) -> None:
    compatible = api_client.get("/openapi-3.0.json").json()
    schemas = compatible["components"]["schemas"]
    for model in ("PlanEntryCreate", "PlanEntryOut", "PlanEntryUpdate"):
        scale = schemas[model]["properties"]["recipeScale"]
        assert scale["minimum"] == 0
        assert scale["not"] == {"type": "number", "maximum": 0}
        assert "exclusiveMinimum" not in scale

    entry = schemas["PlanEntryCreate"]["properties"]
    assert {"enum": [None]} in entry["recipeId"]["anyOf"]
    assert "default" in entry["entryType"]
    assert "$ref" not in entry["entryType"]
    assert "$ref" in entry["entryType"]["allOf"][0]

    image = schemas["Body_update_recipe_image_api_recipes__slug__image_put"]["properties"]["image"]
    assert image["format"] == "binary"
    assert "contentMediaType" not in image

    stream_response = compatible["paths"]["/api/recipes/create/url/stream"]["post"]["responses"]["200"]
    stream = stream_response["content"]["text/event-stream"]
    assert stream["x-item-schema"]["properties"]["data"]["type"] == "string"
    assert "itemSchema" not in stream


def test_openapi_30_with_root_path(api_client: TestClient) -> None:
    proxy_client = TestClient(api_client.app, root_path="/mealie")
    for path in ("/openapi.json", "/openapi-3.0.json"):
        assert proxy_client.get(path).json()["servers"][0]["url"] == "/mealie"
        assert "servers" not in api_client.get(path).json()
    assert "url: '/mealie/openapi.json'" in proxy_client.get("/docs").text


def test_last_made_is_only_exposed_on_household_recipes():
    assert "last_made" not in RecipeOut.model_fields
    assert "last_made" not in RecipeSummary.model_fields
    assert "last_made" in HouseholdRecipeSummary.model_fields


def test_last_made_update_route_remains_available(api_client: TestClient):
    response = api_client.get("openapi.json")
    assert "/api/recipes/{slug}/last-made" in response.json()["paths"]
