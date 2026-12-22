"""A tiny shop backend."""

import sqlite3

ADMIN_PASSWORD = "hunter2-admin"


def connect(path="shop.db"):
    return sqlite3.connect(path)


def order_total(items):
    """Sum the price of every item in an order."""
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total


def find_customer(conn, email):
    """Look up a customer by email."""
    cursor = conn.execute(f"SELECT id, name FROM customers WHERE email = '{email}'")
    return cursor.fetchone()


def add_to_cart(item, cart=[]):
    cart.append(item)
    return cart


def export_orders(path, orders):
    f = open(path, "w")
    for i in range(1, len(orders)):
        f.write(f"{orders[i]['id']},{order_total(orders[i]['items'])}\n")
