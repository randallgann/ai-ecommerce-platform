"""AI-powered recommendation service."""

import random
from typing import Optional
from app.services.inventory import get_products, get_product_by_id


def get_recommendations(customer_id: Optional[str] = None,
                       product_id: Optional[int] = None,
                       limit: int = 4) -> list:
    """Get product recommendations.

    Uses a combination of:
    - Collaborative filtering (customer-based)
    - Content-based filtering (product similarity)

    Args:
        customer_id: Customer to get recommendations for
        product_id: Product to find similar items for
        limit: Maximum number of recommendations

    Returns:
        List of recommended products
    """
    all_products = get_products()

    if product_id:
        # Content-based: find similar products
        return _get_similar_products(product_id, all_products, limit)

    # For demo: return top-rated products with some randomization
    # In production, this would use actual ML models
    sorted_products = sorted(
        all_products,
        key=lambda p: (p['rating'] * p['reviews']),
        reverse=True
    )

    # Add some randomization for variety
    top_products = sorted_products[:limit * 2]
    random.shuffle(top_products)

    return top_products[:limit]


def _get_similar_products(product_id: int, all_products: list, limit: int) -> list:
    """Find products similar to the given product."""
    target = get_product_by_id(product_id)
    if not target:
        return []

    # Score products by similarity
    scored = []
    for product in all_products:
        if product['id'] == product_id:
            continue

        score = 0

        # Same category is a strong signal
        if product['category'] == target['category']:
            score += 50

        # Similar price range
        price_diff = abs(product['price'] - target['price'])
        if price_diff < 20:
            score += 30
        elif price_diff < 50:
            score += 15

        # High rating bonus
        score += product['rating'] * 5

        scored.append((product, score))

    # Sort by score and return top matches
    scored.sort(key=lambda x: x[1], reverse=True)
    return [p for p, _ in scored[:limit]]


def get_cart_recommendations(cart_item_ids: list, limit: int = 3) -> list:
    """Get recommendations based on cart contents.

    Uses association rules to find "frequently bought together" items.
    """
    if not cart_item_ids:
        return get_recommendations(limit=limit)

    all_products = get_products()

    # Get categories in cart
    cart_categories = set()
    cart_ids = set(int(id) for id in cart_item_ids)

    for product in all_products:
        if product['id'] in cart_ids:
            cart_categories.add(product['category'])

    # Find complementary products (different categories, high rated)
    candidates = []
    for product in all_products:
        if product['id'] in cart_ids:
            continue

        score = product['rating'] * 10

        # Bonus for complementary categories
        if product['category'] not in cart_categories:
            score += 20

        candidates.append((product, score))

    candidates.sort(key=lambda x: x[1], reverse=True)
    return [p for p, _ in candidates[:limit]]


def get_trending_products(limit: int = 4) -> list:
    """Get trending products based on recent activity."""
    # In production, this would analyze recent views/purchases
    all_products = get_products()

    # Sort by review count (proxy for popularity)
    trending = sorted(all_products, key=lambda p: p['reviews'], reverse=True)
    return trending[:limit]
