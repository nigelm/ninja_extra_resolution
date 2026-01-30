import pytest
from ninja_extra_resolution.api import ApiController
from ninja_extra.testing import TestClient


class TestApiController:
    @pytest.mark.parametrize(
        ("target", "name"),
        [
            ("/one", "endpoint_one"),
            ("/two", "endpoint_two"),
            ("/three", "endpoint_three"),
            ("/four", "endpoint_something"),
            ("/five", "endpoint_something"),
        ],
    )
    def test_get_users(self, target, name):
        client = TestClient(ApiController)
        response = client.get(target)
        assert response.status_code == 200
        assert response.json() == {"name": name}
