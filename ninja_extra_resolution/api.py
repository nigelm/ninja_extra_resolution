"""API stuff."""

from ninja_extra import ControllerBase, api_controller, route
from ninja_extra import NinjaExtraAPI

# -------------------------------------------------------------------------------------------------------------------- #
api = NinjaExtraAPI(
    urls_namespace="api",
    # docs_url="/docs",
    title="My API",
)

# -------------------------------------------------------------------------------------------------------------------- #


@api_controller("")
class ApiController(ControllerBase):
    @route.get("/one")
    def endpoint_one(self):
        return {"name": "endpoint_one"}

    @route.get("/two")
    def endpoint_two(self):
        return {"name": "endpoint_two"}

    @route.get("/three")
    def endpoint_three(self):
        return {"name": "endpoint_three"}

    @route.get("/{something}")
    def endpoint_something(self, something: str):
        return {"name": "endpoint_something"}


# -------------------------------------------------------------------------------------------------------------------- #
api.register_controllers(ApiController)
# -------------------------------------------------------------------------------------------------------------------- #
