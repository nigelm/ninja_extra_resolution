# Testing Ninja Extra Endpoint Resolution

A small test app to show up an issue with endpoint resolution in `django-ninja-extra`

The API is intended to handle the following endpoints:-

- `/api/one`
- `/api/two`
- `/api/three`
- `/api/*` (where * is a wildcard matching anything)

The test in `tests/test_api.py` tests these endpoints.

The test works with `django-ninja-extra` version `0.30.6` and fails with `django-ninja-extra`
version `0.30.8`.

______________________________________________________________________
