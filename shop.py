"""A tiny shop backend."""

import sqlite3


def connect(path="shop.db"):
    return sqlite3.connect(path)


def order_total(items):
    """Sum the price of every item in an order."""
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total
