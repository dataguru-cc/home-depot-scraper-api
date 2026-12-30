# Home Depot Scraper API

Scrape Home Depot with a JSON API. This repo has working Python examples for DataGuru's Home Depot scraper APIs: Home Depot Product Details and Home Depot Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Home Depot APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Home Depot Product Details](#home-depot-product-details) | Get maximum detailed product data from a HomeDepot.com product URL using deep Apollo state and schema parsing. | $0.0022 | [https://dataguru.cc/apis/homedepot-product-details/](https://dataguru.cc/apis/homedepot-product-details/) |
| [Home Depot Product Search](#home-depot-product-search) | Search HomeDepot.com by keyword and get matching products with prices, ratings, review counts, images, inventory, and badges. | $0.0012 | [https://dataguru.cc/apis/homedepot-product-search/](https://dataguru.cc/apis/homedepot-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/home-depot-scraper-api.git
cd home-depot-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py homedepot-product-details
```

## Examples

Every example covers all 2 Home Depot APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O home-depot.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Home Depot Product Details

Get maximum detailed product data from a HomeDepot.com product URL using deep Apollo state and schema parsing.

- Endpoint: `POST https://api.dataguru.cc/api/v1/homedepot/products/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/homedepot-product-details/
- Documentation: https://dataguru.cc/documentation/homedepot-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Home Depot product URL (e.g. https://www.homedepot.com/p/.../322138483). |

**Response fields:** `item_id`, `title`, `brand`, `model_number`, `store_sku_number`, `url`, `categories`, `price`, `rating`, `qa_stats`, `availability`, `description`, `highlights`, `bullet_descriptions`, `key_features`, `specifications`, `specifications_detailed`, `images`, `video`, `badges`, `manuals_and_guides`, `collection`, `return_policy`, `product_department`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/homedepot/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.homedepot.com/p/DEWALT-20V-MAX-Cordless-1-2-in-Drill-Driver-2-20V-1-3Ah-Batteries-Charger-and-Bag-DCD771C2/204279858"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "item_id": "204279858",
  "title": "20V MAX Cordless 1/2 in. Drill/Driver, (2) 20V 1.3Ah Batteries, Charger and Bag",
  "brand": "DEWALT",
  "model_number": "DCD771C2",
  "store_sku_number": "1000014677",
  "url": "https://www.homedepot.com/p/DEWALT-20V-MAX-Cordless-1-2-in-Drill-Driver-2-20V-1-3Ah-Batteries-Charger-and-Bag-DCD771C2/204279858",
  "categories": [
    "Tools",
    "Power Tools",
    "Drills",
    "Power Drills"
  ],
  "price": {
    "current_price": 129.0,
    "original_price": 179.0,
    "dollar_off": 50,
    "percentage_off": 28,
    "savings_center": "Special Buys",
    "unit_of_measure": "each",
    "currency": "USD",
    "price_valid_until": "01/31/2027"
  },
  "rating": {
    "average_rating": 4.62,
    "total_reviews": 11469
  },
  "qa_stats": {
    "total_questions": 736
  },
  "availability": {
    "in_stock": true,
    "buyable": true,
    "quantity_limit": 5
  },
  "description": "Complete jobs in tight spots with the lightweight 20V MAX compact drill/driver. 20V MAX cordless drill driver kit delivers compact performance for drilling and fastening in tight spaces, overhead applications, and everyday jobsite tasks. Designed for portability and control, this lightweight tool helps users work comfortably while still providing the power and speed needed for a wide range of…",
  "highlights": [
    "Includes Drill Driver & Tool Bag",
    "(2) 20-Volt Batteries 1.3Ah & Charger",
    "Compatible w/ All (200+) DEWALT 20-Volt MAX Batteries & Chargers"
  ],
  "bullet_descriptions": [
    "Compact Performance - Lightweight design fits into tight areas",
    "Power for Everyday Applications - High-output motor delivers up to 300 unit watts out to help handle a wide range of drilling and fastening tasks",
    "Control Your Speed - Two-speed transmission supports drilling and fastening with settings of 0 to 450 and 0 to 1500 revolutions per minute",
    "Secure Bit Retention - 1/2 inch single-sleeve ratcheting chuck provides tight bit gripping strength",
    "Work More Comfortably - Ergonomic handle is designed to help improve comfort and control during extended use"
  ],
  "key_features": {
    "Battery Voltage (V)": "20V",
    "Chuck Size (In.)": "1/2 In.",
    "Cordless/Corded": "Cordless",
    "Motor Type": "Brushed",
    "Included": "Charger",
    "Battery Amp Hours": "1.3 Ah",
    "Chuck Type": "Keyless"
  },
  "specifications": {
    "Battery Amp Hours": "1.3 Ah",
    "Battery Power Type": "Lithium Ion",
    "Battery Voltage (V)": "20V",
    "Battery/Charger": "2 Batteries & Charger Included",
    "Charger Included": "Charger Included",
    "Chuck Size (In.)": "1/2 In.",
    "Chuck Type": "Keyless",
    "Cordless Tool Type": "Drill/Driver",
    "Cordless/Corded": "Cordless",
    "Included": "Battery Included,Charger,Tool Bag",
    "Maximum Speed (RPM)": "1500 RPM",
    "Motor Type": "Brushed",
    "Number of Total Batteries Included": "2",
    "Power Tool Features": "Keyless Chuck,Variable Speed",
    "Product Weight (lb.)": "6.75 lb",
    "Returnable": "90-Day",
    "Tools Product Type": "Power Tool",
    "Torque (lb-in)": "0 In lbs",
    "Manufacturer Warranty": "3 Year Limited Warranty",
    "Product Depth (in.)": "13.875 in",
    "Product Height (in.)": "4.25 in",
    "Product Width (in.)": "9.875 in"
  },
  "specifications_detailed": [
    {
      "category": "Specifications",
      "name": "Battery Amp Hours",
      "value": "1.3 Ah"
    },
    {
      "category": "Specifications",
      "name": "Battery Power Type",
      "value": "Lithium Ion"
    },
    {
      "category": "Specifications",
      "name": "Battery Voltage (V)",
      "value": "20V"
    }
  ],
  "images": [
    "https://images.thdstatic.com/productImages/8ce58216-d57a-4e42-bd08-1981d630f6fe/svn/dewalt-power-drills-dcd771c2-64_1000.jpg",
    "https://images.thdstatic.com/productImages/26d5ac8e-18c5-4d42-bc9c-db5bc83a1c11/svn/dewalt-power-drills-dcd771c2-e1_1000.jpg",
    "https://images.thdstatic.com/productImages/31aa0c55-d497-443f-957a-d3e13370a604/svn/dewalt-power-drills-dcd771c2-40_1000.jpg",
    "https://images.thdstatic.com/productImages/fe0c9a1e-0d77-4422-a706-b5c0d5a12c8d/svn/dewalt-power-drills-dcd771c2-a0_1000.jpg",
    "https://images.thdstatic.com/productImages/8e0f0bbc-1508-4773-995c-8ea601f9aedc/svn/dewalt-power-drills-dcd771c2-1d_1000.jpg"
  ],
  "video": {
    "name": "DEWALT 20V MAX Cordless 1/2 in. Drill/Driver, (2) 20V 1.3Ah Batteries, Charger and Bag DCD771C2",
    "description": "Informational Video",
    "thumbnail_url": "https://cf-images.us-east-1.prod.boltdns.net/v1/jit/1834613806001/ddb81683-f625-4770-bd63-7a213bf65ecd/main/160x90/12s522ms/match/image.jpg?pubId=66036796001",
    "content_url": "https://fastly-signed-us-east-1-prod.brightcovecdn.com/media/v1/pmp4/static/clear/1834613806001/ddb81683-f625-4770-bd63-7a213bf65ecd/07b0d069-e282-4d47-9592-6a61fb008644/main.mp4?fastly_token=NmI0NjI5ODFfNzdiMDE1NWNkN2VkMDA4MjdiYjFkMGU0NzI4MDYzNDZiMDM3ZmM1Yjg4OTU1ZTliN2ZhYTMxMjRmMjY4YjgzMl8vL2Zhc3RseS1zaWduZWQtdXMtZWFzdC0xLXByb2QuYnJpZ2h0Y292ZWNkbi5jb20vbWVkaWEvdjEvcG1wNC9zdGF0aWMvY2xlYXIvMTgzNDYxMzgwNjAwMS9kZGI4MTY4My1mNjI1LTQ3NzAtYmQ2My03YTIxM2JmNjVlY2QvMDdiMGQwNjktZTI4Mi00ZDQ3LTk1OTItNmE2MWZiMDA4NjQ0L21haW4ubXA0&pubid=66036796001"
  },
  "badges": [
    {
      "name": "top rated",
      "label": "Top Rated"
    },
    {
      "name": "Event Badge",
      "label": "Tool Savings"
    }
  ],
  "manuals_and_guides": [
    {
      "name": "SDS",
      "url": "https://images.thdstatic.com/catalog/pdfImages/1c/1cf97a51-54cb-47ca-94eb-1403e3ce78b4.pdf"
    },
    {
      "name": "Warranty",
      "url": "https://images.thdstatic.com/catalog/pdfImages/d8/d8b6a249-15c1-4683-b329-540f25f1babb.pdf"
    },
    {
      "name": "Use and Care Manual",
      "url": "https://images.thdstatic.com/catalog/pdfImages/45/45efd82f-7610-4736-98e1-cfb1086f0669.pdf"
    }
  ],
  "collection": {
    "name": "DEWALT Garage Collection",
    "collection_id": "Family-311372814",
    "url": "https://www.homedepot.com/collection/Hardware/DEWALT-Garage-Collection/Family-311372814?omsid=204279858"
  },
  "return_policy": {
    "returnable": "90-Day",
    "return_days": 90
  },
  "product_department": "25",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Home Depot Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Home Depot Product Search

Search HomeDepot.com by keyword and get matching products with prices, ratings, review counts, images, inventory, and badges.

- Endpoint: `POST https://api.dataguru.cc/api/v1/homedepot/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/homedepot-product-search/
- Documentation: https://dataguru.cc/documentation/homedepot-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return. Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "dewalt drill" |

**Response fields:** `query`, `total_results`, `total_found`, `returned_results`, `returned_count`, `bread_crumbs`, `related_searches`, `visual_navigation`, `products`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/homedepot/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "dewalt drill"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "dewalt drill",
  "total_results": 2612,
  "total_found": 2612,
  "returned_results": 24,
  "returned_count": 24,
  "bread_crumbs": [
    "Tools"
  ],
  "related_searches": [
    "dewalt hammer drill",
    "dewalt xr drill",
    "dewalt impact driver",
    "milwaukee drill",
    "dewalt impact"
  ],
  "visual_navigation": [
    {
      "label": "Power Tool Accessories",
      "url": "https://www.homedepot.com/b/Tools-Power-Tool-Accessories/N-5yc1vZc246/Ntk-elasticplus/Ntt-dewalt+drill?Ntx=mode+matchpartialmax&NCNI-5",
      "category_id": "562614"
    },
    {
      "label": "Power Tool Batteries",
      "url": "https://www.homedepot.com/b/Tools-Power-Tool-Batteries-Chargers-Power-Tool-Batteries/N-5yc1vZc809/Ntk-elasticplus/Ntt-dewalt+drill?Ntx=mode+matchpartialmax&NCNI-5",
      "category_id": "570249"
    },
    {
      "label": "Drills",
      "url": "https://www.homedepot.com/b/Tools-Power-Tools-Drills/N-5yc1vZc27f/Ntk-elasticplus/Ntt-dewalt+drill?Ntx=mode+matchpartialmax&NCNI-5",
      "category_id": "562731"
    }
  ],
  "products": [
    {
      "item_id": "322138372",
      "title": "Atomic 20V Lithium-Ion Cordless Compact 1/2 in. Drill/Driver Kit with 2.0Ah Battery and Charger",
      "brand": "DEWALT",
      "model_number": "DCD794D1",
      "store_sku_number": "1008373177",
      "url": "https://www.homedepot.com/p/DEWALT-Atomic-20V-Lithium-Ion-Cordless-Compact-1-2-in-Drill-Driver-Kit-with-2-0Ah-Battery-and-Charger-DCD794D1/322138372",
      "price": {
        "current_price": 99.0,
        "original_price": 179.0,
        "dollar_off": 80,
        "percentage_off": 45,
        "savings_center": "New Lower Prices",
        "unit_of_measure": "each",
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.73,
        "total_reviews": 6170
      },
      "primary_image": "https://images.thdstatic.com/productImages/043ec0c7-5003-4f12-ac48-2456c1cea28c/svn/dewalt-power-drills-dcd794d1-64_1000.jpg",
      "images": [
        "https://images.thdstatic.com/productImages/043ec0c7-5003-4f12-ac48-2456c1cea28c/svn/dewalt-power-drills-dcd794d1-64_1000.jpg",
        "https://images.thdstatic.com/productImages/ca20a559-9e56-4467-b907-2e07ab3342f3/svn/dewalt-power-drills-dcd794d1-e4_1000.jpg"
      ],
      "badges": [
        {
          "name": "bestseller",
          "label": "Best Seller"
        },
        {
          "name": "exclusive",
          "label": "Exclusive"
        }
      ],
      "categories": [
        "Tools",
        "Power Tools",
        "Drills",
        "Power Drills"
      ],
      "fulfillment": {
        "in_stock": true,
        "free_shipping": true,
        "pickup_available": true,
        "delivery_available": true,
        "store_quantity": 17,
        "online_quantity": 47
      },
      "collection": {
        "name": "DEWALT ATOMIC Compact 20-Volt Collection",
        "collection_id": "Family-309356054",
        "url": "https://www.homedepot.com/collection/Tools/DEWALT-ATOMIC-Compact-20-Volt-Collection/Family-309356054?omsid=322138372"
      },
      "returnable": "90-Day",
      "product_department": "Power Drills",
      "product_type": "MERCHANDISE"
    },
    {
      "item_id": "315994093",
      "title": "Atomic 20V Max Lithium-Ion Brushless Cordless Compact 1/4 in. Impact Driver Kit with 2.0Ah Battery and Charger",
      "brand": "DEWALT",
      "model_number": "DCF809D1",
      "store_sku_number": "1008340628",
      "url": "https://www.homedepot.com/p/DEWALT-Atomic-20V-Max-Lithium-Ion-Brushless-Cordless-Compact-1-4-in-Impact-Driver-Kit-with-2-0Ah-Battery-and-Charger-DCF809D1/315994093",
      "price": {
        "current_price": 99.0,
        "original_price": 179.0,
        "dollar_off": 80,
        "percentage_off": 45,
        "savings_center": "New Lower Prices",
        "unit_of_measure": "each",
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.71,
        "total_reviews": 909
      },
      "primary_image": "https://images.thdstatic.com/productImages/7da0c5af-60d9-414c-9afb-dcd90ae12425/svn/dewalt-impact-drivers-dcf809d1-64_1000.jpg",
      "images": [
        "https://images.thdstatic.com/productImages/7da0c5af-60d9-414c-9afb-dcd90ae12425/svn/dewalt-impact-drivers-dcf809d1-64_1000.jpg",
        "https://images.thdstatic.com/productImages/2f06204d-7159-48b9-ab02-11c7f2c36de7/svn/dewalt-impact-drivers-dcf809d1-e4_1000.jpg"
      ],
      "badges": [
        {
          "name": "bestseller",
          "label": "Best Seller"
        },
        {
          "name": "exclusive",
          "label": "Exclusive"
        }
      ],
      "categories": [
        "Tools",
        "Power Tools",
        "Drills",
        "Impact Drivers"
      ],
      "fulfillment": {
        "in_stock": true,
        "free_shipping": true,
        "pickup_available": true,
        "delivery_available": true,
        "store_quantity": 18,
        "online_quantity": 44
      },
      "collection": {
        "name": "DEWALT ATOMIC Compact 20-Volt Collection",
        "collection_id": "Family-309356054",
        "url": "https://www.homedepot.com/collection/Tools/DEWALT-ATOMIC-Compact-20-Volt-Collection/Family-309356054?omsid=315994093"
      },
      "returnable": "90-Day",
      "product_department": "Impact Drivers",
      "product_type": "MERCHANDISE"
    },
    {
      "item_id": "316251424",
      "title": "ATOMIC 20V MAX Cordless Brushless Ultra-Compact 5/8 in. SDS Plus Hammer Drill (Tool Only)",
      "brand": "DEWALT",
      "model_number": "DCH172B",
      "store_sku_number": "1006212962",
      "url": "https://www.homedepot.com/p/DEWALT-ATOMIC-20V-MAX-Cordless-Brushless-Ultra-Compact-5-8-in-SDS-Plus-Hammer-Drill-Tool-Only-DCH172B/316251424",
      "price": {
        "current_price": 219.0,
        "original_price": 219.0,
        "dollar_off": 0.0,
        "percentage_off": 0.0,
        "savings_center": "Buy One Get One",
        "unit_of_measure": "each",
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.48,
        "total_reviews": 721
      },
      "primary_image": "https://images.thdstatic.com/productImages/c374a9ab-250c-41a2-a5b8-1d5a84eab1d9/svn/dewalt-hammer-drills-dch172b-64_1000.jpg",
      "images": [
        "https://images.thdstatic.com/productImages/c374a9ab-250c-41a2-a5b8-1d5a84eab1d9/svn/dewalt-hammer-drills-dch172b-64_1000.jpg",
        "https://images.thdstatic.com/productImages/d2531393-b029-4ffa-8dcd-0d7209f4b0ca/svn/dewalt-hammer-drills-dch172b-e4_1000.jpg"
      ],
      "badges": [
        {
          "name": "bestseller",
          "label": "Best Seller"
        },
        {
          "name": "top rated",
          "label": "Top Rated"
        }
      ],
      "categories": [
        "Tools",
        "Power Tools",
        "Drills",
        "Hammer Drills"
      ],
      "fulfillment": {
        "in_stock": true,
        "free_shipping": true,
        "pickup_available": true,
        "delivery_available": true,
        "store_quantity": 9,
        "online_quantity": 20
      },
      "collection": null,
      "returnable": "90-Day",
      "product_department": "Hammer Drills",
      "product_type": "MERCHANDISE"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Home Depot Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
