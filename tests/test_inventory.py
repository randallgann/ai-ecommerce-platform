"""Tests for inventory service."""

import pytest
from app.services.inventory import (
    init_sample_data,
    get_products,
    get_product_by_id,
    get_categories,
    get_low_stock_alerts
)


def setup_module():
    """Initialize sample data before tests."""
    init_sample_data()


def test_get_products():
    """Test getting all products."""
    products = get_products()
    assert len(products) > 0
    assert all('id' in p and 'name' in p for p in products)


def test_get_products_by_category():
    """Test filtering products by category."""
    products = get_products(category='Electronics')
    assert len(products) > 0
    assert all(p['category'] == 'Electronics' for p in products)


def test_get_product_by_id():
    """Test getting a single product."""
    product = get_product_by_id(1)
    assert product is not None
    assert product['id'] == 1


def test_get_categories():
    """Test getting unique categories."""
    categories = get_categories()
    assert len(categories) > 0
    assert 'Electronics' in categories


def test_low_stock_alerts():
    """Test low stock detection."""
    alerts = get_low_stock_alerts(threshold=50)
    assert isinstance(alerts, list)
