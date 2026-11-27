"""Home Depot scraper API: DataGuru Python SDK example.

Runs DataGuru's Home Depot APIs and prints the JSON they return:
  - Home Depot Product Details: $0.0022 per successful request ($2.20 per 1,000)
  - Home Depot Product Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py homedepot-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def homedepot_product_details(dg):
    """Home Depot Product Details: Get maximum detailed product data from a HomeDepot.com product URL using deep Apollo state and schema parsing."""
    return dg.call(
        "homedepot-product-details",
        product_url="https://www.homedepot.com/p/DEWALT-20V-MAX-Cordless-1-2-in-Drill-Driver-2-20V-1-3Ah-Batteries-Charger-and-Bag-DCD771C2/204279858",
    )


def homedepot_product_search(dg):
    """Home Depot Product Search: Search HomeDepot.com by keyword and get matching products with prices, ratings, review counts, images, inventory, and badges."""
    return dg.call(
        "homedepot-product-search",
        query="dewalt drill",
    )


EXAMPLES = {
    "homedepot-product-details": homedepot_product_details,
    "homedepot-product-search": homedepot_product_search,
}
DEFAULT = ['homedepot-product-details', 'homedepot-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
