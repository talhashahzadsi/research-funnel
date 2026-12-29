"""The small program that this example builds."""
import time


def fetch_orders(get, sleep=time.sleep):
    """Every order. `get(url)` returns (status, headers, body)."""
    orders, url = [], "/orders"
    while url:
        status, headers, body = get(url)
        if status == 429:
            sleep(int(headers["Retry-After"]))
            continue
        orders += body["orders"]
        url = body["next"]  # a new order can shift the pages, so the same order may come twice
    return orders


def daily_total(orders):
    """Total in cents."""
    unique = {o["id"]: o for o in orders if not o.get("refunded_at")}
    return sum(o["cents"] for o in unique.values())  # whole cents, never floats


def to_csv(orders):
    return f"total\n{daily_total(orders) // 100}.{daily_total(orders) % 100:02d}\n"
