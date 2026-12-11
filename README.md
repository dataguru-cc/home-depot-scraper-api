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
- Rate limit: 60 requests/minute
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
  "item_id": "1234567890",
  "title": "string",
  "brand": "string",
  "model_number": "string",
  "store_sku_number": "string",
  "url": "https://example.com/...",
  "categories": [
    "string"
  ],
  "price": {
    "current_price": 0.0,
    "original_price": 0.0,
    "dollar_off": 0.0,
    "percentage_off": 0.0,
    "savings_center": "string",
    "unit_of_measure": "each",
    "currency": "USD",
    "price_valid_until": "string"
  },
  "rating": {
    "average_rating": 0.0,
    "total_reviews": 0
  },
  "qa_stats": {
    "total_questions": 0
  },
  "availability": {
    "in_stock": false,
    "buyable": false,
    "quantity_limit": 0
  },
  "description": "string",
  "highlights": [
    "string"
  ],
  "bullet_descriptions": [
    "string"
  ],
  "key_features": {},
  "specifications": {},
  "specifications_detailed": [
    {
      "category": "string",
      "name": "string",
      "value": "string"
    }
  ],
  "images": [
    "string"
  ],
  "video": {
    "name": "string",
    "description": "string",
    "thumbnail_url": "https://example.com/...",
    "content_url": "https://example.com/..."
  },
  "badges": [
    {
      "name": "string",
      "label": "string"
    }
  ],
  "manuals_and_guides": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "collection": {
    "name": "string",
    "collection_id": "1234567890",
    "url": "https://example.com/..."
  },
  "return_policy": {
    "returnable": "string",
    "return_days": 0
  },
  "product_department": "string",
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
- Rate limit: 60 requests/minute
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
  "query": "string",
  "total_results": 0,
  "total_found": 0,
  "returned_results": 0,
  "returned_count": 0,
  "bread_crumbs": [
    "string"
  ],
  "related_searches": [
    "string"
  ],
  "visual_navigation": [
    {
      "label": "string",
      "url": "https://example.com/...",
      "category_id": "1234567890"
    }
  ],
  "products": [
    {
      "item_id": "1234567890",
      "title": "string",
      "brand": "string",
      "model_number": "string",
      "store_sku_number": "string",
      "url": "https://example.com/...",
      "price": {
        "current_price": 0.0,
        "original_price": 0.0,
        "dollar_off": 0.0,
        "percentage_off": 0.0,
        "savings_center": "string",
        "unit_of_measure": "each",
        "currency": "USD"
      },
      "rating": {
        "average_rating": 0.0,
        "total_reviews": 0
      },
      "primary_image": "string",
      "images": [
        "string"
      ],
      "badges": [
        {
          "name": "string",
          "label": "string"
        }
      ],
      "categories": [
        "string"
      ],
      "fulfillment": {
        "in_stock": false,
        "free_shipping": false,
        "pickup_available": false,
        "delivery_available": false,
        "store_quantity": 0,
        "online_quantity": 0
      },
      "collection": {
        "name": "string",
        "collection_id": "1234567890",
        "url": "https://example.com/..."
      },
      "returnable": "string",
      "product_department": "string",
      "product_type": "string"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
