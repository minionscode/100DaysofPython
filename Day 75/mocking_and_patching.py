# from unittest.mock import Mock

# fake_api = Mock()
# fake_api.get.return_value = "25°C"

# print(fake_api.get())

import requests

def get_user():
    return requests.get(
        "https://api.github.com"
    ).text


from unittest.mock import patch

@patch("requests.get")
def test_user(mock_get):
    mock_get.return_value.text = "Fake User"
    result = get_user()
    print(result)

test_user()
print(get_user())