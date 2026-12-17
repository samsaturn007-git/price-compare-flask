# PriceTracker · Electronics price comparison

A Flask prototype for comparing Amazon and Flipkart listings. Search for a device, inspect the price trend and compare results from both stores on a single page.

![Example iPhone search with Amazon and Flipkart price history and date range controls](docs/screenshots/price-trends.png)

**Simulated data.** The [store adapters](app/products/routes.py) make outbound requests during normal use. The app generates sample listings and price histories locally. The screenshot uses those generators locally. Prices, reviews and changes over time are illustrative.

## Inside a search

| Request | Responsibility |
| --- | --- |
| `GET /products/search` | Render the [comparison interface](app/templates/products/search.html) |
| `GET /products/api/search?query=iPhone` | Combine the two sets of results into a common format |
| `GET /products/api/price-history?query=iPhone` | Generate the chart series for each store |

The [application factory](app/__init__.py) registers separate Flask blueprints for the home page, accounts and products. [SQLAlchemy models](app/models.py) define the persistent records.

## Run locally

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
# Set SECRET_KEY to a unique local value
python -m flask --app run db upgrade
python -m flask --app run run
```

Open [the comparison page](http://127.0.0.1:5000/products/search). SQLite is the default. Set `DATABASE_URL` to select a different development database. Keep the session key and database connection string out of Git.

The original project documentation identifies the license as MIT. This checkout does not include a separate license file.
