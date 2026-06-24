import json
from playwright.sync_api import APIRequestContext
import pytest

@pytest.mark.order(3)

def test_get_all_products(before_each_test: APIRequestContext):
       response  = before_each_test.get(
              "/products",
              #params={ "category":"meat-seafood", "results":2 ,"available":"true"}
              
              )
       assert response.status == 200
       print (json.dumps(response.json(),indent=4))