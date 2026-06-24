import json
import pytest
from playwright.sync_api import APIRequestContext

file_path = "C:\\Users\\PRASAD\\OneDrive\\Desktop\\Playwright training June\\global_data.json"
@pytest.mark.order(8)

def test_replace_an_item(before_each_test: APIRequestContext):
    # Load existing JSON data
    with open(file_path, "r") as file:
        data = json.load(file)
    cart_id = data.get("cart_id")
    items = data.get("item_id", [])
    if not items:
        pytest.skip("No item ids found in global_data.json to replace")

    # Choose an existing item to replace (use the last one)
    old_item_id = items[-1]

    # New item payload to replace the existing item
    payload = {
        "productId": 4643,
        "quantity": 3
    }

    # Send PUT request to replace the item
    response = before_each_test.put(f"/carts/{cart_id}/items/{old_item_id}", data=payload)
    # Status 204 means success (No Content)
    assert response.status in (200, 201, 204)

    # Only try to parse JSON if response has content
    if response.status in (200, 201):
        response_json = response.json()
        print(json.dumps(response_json, indent=4))
        new_item_id = response_json.get("itemId")
        if new_item_id and new_item_id != old_item_id:
            try:
                idx = data["item_id"].index(old_item_id)
                data["item_id"][idx] = new_item_id
            except ValueError:
                data["item_id"].append(new_item_id)
            with open(file_path, "w") as file:
                json.dump(data, file, indent=4)
        print(f"Replaced item {old_item_id} -> {new_item_id}")
    else:
        print(f"Item replaced successfully (status 204 - No Content)")
        print(f"Replaced item {old_item_id}")

