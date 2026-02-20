import requests
from tenacity import (
    retry,
    stop_after_attempt,
    wait_fixed,
    retry_if_exception_type,
)

PRODUCT_SERVICE_URL = "http://product-service:8002/products/"


class ProductServiceUnavailable(Exception):
    pass


@retry(
    stop=stop_after_attempt(3),
    wait=wait_fixed(2),
    retry=retry_if_exception_type(
        (requests.exceptions.RequestException, ProductServiceUnavailable)
    ),
    reraise=True
)
def call_product_service():
    response = requests.get(PRODUCT_SERVICE_URL, timeout=3)

    if response.status_code != 200:
        raise ProductServiceUnavailable(
            f"Product service failed with {response.status_code}"
        )

    return response.json()
