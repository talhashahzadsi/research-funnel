# Notes on the shop API (made up for this example)

Orders come from `GET /orders`, 100 per page. The next page is in the `next` field, and the last page has `next: null`.
The limit is 60 requests a minute. Going over it returns status 429 with a `Retry-After` header in seconds.
Prices are whole numbers in cents. Never store them as floats, because rounding errors add up in the totals.
Refunded orders keep status `paid` and get a `refunded_at` date, so a total that ignores that field is too high.
There is also a webhook for new orders. We only need a nightly report, so polling once a night is enough.
The finance team wants CSV now and may ask for Excel next year.
