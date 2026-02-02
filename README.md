# AI-Enhanced E-Commerce Platform

A full-featured e-commerce platform with AI-powered product recommendations, intelligent inventory management, and customer behavior analytics. Built with Python and Flask, featuring machine learning for personalized shopping experiences.

## Features

- **AI Product Recommendations**: ML-powered suggestions based on browsing history and purchase patterns
- **Smart Inventory Management**: Predictive stock levels and automated reorder alerts
- **Customer Behavior Analytics**: Real-time insights into shopping patterns and trends
- **Intelligent Search**: Semantic product search with relevance ranking
- **Dynamic Pricing Insights**: Market-aware pricing recommendations
- **Shopping Cart**: Persistent cart with AI-suggested additions
- **Order Management**: Streamlined checkout and order tracking

## Tech Stack

- **Backend**: Python 3.11+ with Flask
- **ML/AI**: scikit-learn for recommendations, pandas for analytics
- **Database**: SQLite (demo) / PostgreSQL (production)
- **Frontend**: HTML5, Tailwind CSS, Alpine.js
- **Deployment**: Docker, Google Cloud Run

## Project Structure

```
ai-ecommerce-platform/
├── app/
│   ├── __init__.py           # Flask app factory
│   ├── routes/
│   │   ├── shop.py           # Store pages
│   │   ├── cart.py           # Cart operations
│   │   ├── api.py            # REST API
│   │   └── admin.py          # Admin dashboard
│   ├── services/
│   │   ├── recommendations.py # AI recommendation engine
│   │   ├── analytics.py      # Customer analytics
│   │   └── inventory.py      # Stock management
│   ├── models/
│   │   ├── product.py        # Product model
│   │   ├── order.py          # Order model
│   │   └── customer.py       # Customer model
│   ├── templates/
│   │   ├── base.html
│   │   ├── shop/
│   │   └── admin/
│   └── static/
├── tests/
├── Dockerfile
├── requirements.txt
├── config.py
└── run.py
```

## Getting Started

### Prerequisites

- Python 3.11+
- pip

### Local Development

```bash
# Clone the repository
git clone https://github.com/randallgann/ai-ecommerce-platform.git
cd ai-ecommerce-platform

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize the database with sample products
python -c "from app import create_app; from app.services.inventory import init_sample_data; app = create_app(); init_sample_data()"

# Run the application
python run.py
```

Visit `http://localhost:5000` to browse the store.

### Docker

```bash
# Build the image
docker build -t ai-ecommerce-platform .

# Run the container
docker run -p 5000:5000 ai-ecommerce-platform
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/products` | GET | List all products |
| `/api/products/<id>` | GET | Get product details |
| `/api/recommendations/<customer_id>` | GET | Get AI recommendations |
| `/api/cart` | GET/POST | View/update cart |
| `/api/analytics/trends` | GET | Sales trends data |
| `/api/inventory/alerts` | GET | Low stock alerts |

## AI Features

### Recommendation Engine

The platform uses collaborative filtering and content-based filtering to provide personalized product recommendations:

- **Similar Products**: Based on product attributes and categories
- **Frequently Bought Together**: Association rule mining
- **Personalized For You**: Based on browsing and purchase history

### Inventory Prediction

ML models predict:
- Optimal reorder points
- Demand forecasting
- Seasonal trend adjustments

## Configuration

Environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `FLASK_ENV` | Environment | production |
| `PORT` | Server port | 5000 |
| `DATABASE_URL` | Database connection | sqlite:///store.db |
| `RECOMMENDATION_MODEL` | ML model to use | collaborative |

## Deployment

### Google Cloud Run

```bash
gcloud run deploy ai-ecommerce-platform \
  --source . \
  --region us-central1 \
  --platform managed \
  --allow-unauthenticated
```

## License

MIT License - see [LICENSE](LICENSE) for details.

## Author

Randall Gann - [gannsystems.pro](https://gannsystems.pro)
