import pytest
from unittest.mock import patch
from osm_api import search_restaurants

# Test 1: Does our code correctly parse a successful response and remove duplicates?
@patch('osm_api.requests.post')
def test_search_restaurants_success(mock_post):
    # 1. Arrange: Create a fake network response
    mock_post.return_value.status_code = 200
    mock_post.return_value.json.return_value = {
        "elements": [
            {"tags": {"name": "Luigi's Pizza"}},
            {"tags": {"name": "Mario's Pasta"}},
            {"tags": {"name": "Luigi's Pizza"}} # We deliberately add a duplicate
        ]
    }

    # 2. Act: Call our function
    results = search_restaurants("italian")

    # 3. Assert: Verify the function did its job
    assert len(results) == 2  # It should have removed the duplicate!
    assert "Luigi's Pizza" in results
    assert "Mario's Pasta" in results

# Test 2: Does our code safely handle server errors without crashing?
@patch('osm_api.requests.post')
def test_search_restaurants_error(mock_post):
    # 1. Arrange: Simulate a 406 Not Acceptable error
    mock_post.return_value.status_code = 406

    # 2. Act: Call the function
    results = search_restaurants("mexican")

    # 3. Assert: It should safely return an empty list, not crash the app
    assert results == []

# Test 3: Does our code handle network timeouts/crashes gracefully?
@patch('osm_api.requests.post')
def test_search_restaurants_exception(mock_post):
    # 1. Arrange: Simulate the internet cutting out entirely
    mock_post.side_effect = Exception("Connection timed out")

    # 2. Act: Call the function
    results = search_restaurants("asian")

    # 3. Assert: It should catch the exception and return an empty list
    assert results == []