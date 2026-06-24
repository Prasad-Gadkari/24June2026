import json
from playwright.sync_api import APIRequestContext
import pytest


file_path = "C:\\Users\\PRASAD\\OneDrive\\Desktop\\Playwright training June\\global_data.json"
@pytest.mark.order(6)
def test_modify_item(before_each_test: APIRequestContext):
    # Load the global data from the JSON file
    with open(file_path, "r") as file:
        data = json.load(file)
    
    cart_id = data.get("cart_id")
    item_ids = data.get("item_id", [])
    if not item_ids:
        pytest.skip("No item ids found in global_data.json")
    
    # Use the first item in the list
    item_id = item_ids[0]
    
    # Define the payload to modify the item in the cart
    payload = {
        "quantity": 7
    }
    
    # Send a PUT request to modify the item in the cart
    response = before_each_test.put(f"/carts/{cart_id}/items/{item_id}", data=payload)
    
    # Assert that the response status is 204 (No Content)
    assert response.status == 204
    
    # Print the response for debugging purposes
    print(response.text)

    
