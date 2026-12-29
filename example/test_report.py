from report import daily_total, fetch_orders

A, B = {"id": 1, "cents": 1999}, {"id": 2, "cents": 500, "refunded_at": "2026-05-01"}


def test_reads_every_page():
    pages = {"/orders": {"orders": [A], "next": "/orders?page=2"}, "/orders?page=2": {"orders": [B], "next": None}}
    assert fetch_orders(lambda url: (200, {}, pages[url])) == [A, B]


def test_waits_after_429():
    answers, waited = [(429, {"Retry-After": "7"}, None), (200, {}, {"orders": [A], "next": None})], []
    assert fetch_orders(lambda url: answers.pop(0), waited.append) == [A]
    assert waited == [7]


def test_total_skips_refunds_and_doubles():
    assert daily_total([A, A, B]) == 1999
