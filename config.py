import os


class Config:
    """Application configuration."""

    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

    # Database
    DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///store.db')

    # Recommendation engine
    RECOMMENDATION_MODEL = os.environ.get('RECOMMENDATION_MODEL', 'collaborative')
    RECOMMENDATIONS_COUNT = int(os.environ.get('RECOMMENDATIONS_COUNT', 4))

    # Inventory
    LOW_STOCK_THRESHOLD = int(os.environ.get('LOW_STOCK_THRESHOLD', 10))
    REORDER_POINT = int(os.environ.get('REORDER_POINT', 5))
