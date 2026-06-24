import json
from playwright.sync_api import APIRequestContext
import pytest


file_path = "C:\\Users\\PRASAD\\OneDrive\\Desktop\\Playwright training June\\global_data.json"

@pytest.mark.order(5)
@pytest.mark.parametrize("pid",[1225, 1709, 1710, 2177 , 2585])
@pytest.mark.dependency(scope="session", name="add_item_to_cart", depends=["create_cart"])

def test_add_an_item_to_cart(before_each_test: APIRequestContext, pid):
    # Load existing JSON data
    with open(file_path, "r") as file:
        data = json.load(file)
    cart_id = data.get("cart_id")
    payload = {
        "productId": pid,
        "quantity": 2
    }
    response = before_each_test.post(
        f"/carts/{cart_id}/items",
        data=payload
    )
    assert response.status == 201
    response_json = response.json()
    new_item_id = response_json["itemId"]
    print(json.dumps(response_json, indent=4))

     # Append new item id
    data["item_id"].append(new_item_id)

    # Save updated JSON
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)
    print(f"Added Item ID: {new_item_id}")