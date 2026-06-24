import time
from playwright.sync_api import Playwright


def test_status_24thjune2026(before_each_test):
    """GET /status API test. Retries until success up to a timeout."""
    request = before_each_test
    max_attempts = 10
    delay_seconds = 2
    last_exception = None

    for attempt in range(1, max_attempts + 1):
        response = request.get("/status")
        try:
            assert response.status == 200
            assert response.json() == {"status": "UP"}
            return
        except AssertionError as exc:
            last_exception = exc
            if attempt < max_attempts:
                time.sleep(delay_seconds)
                continue
            raise