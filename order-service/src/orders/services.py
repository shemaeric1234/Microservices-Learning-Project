import requests

def get_product(product_id):
    response = requests.get(f"http://localhost:8002/api/products/{product_id}/",timeout=3)
 
    if response.status_code != 200: 
        raise Exception("Product service unavailable") 
        
    response.raise_for_status()
    return response.json()
