# Contribution Attribution

Reconcile a reported portfolio return against its underlying positions for one period. This is a small diagnostic for the awkward case when the numbers in a performance report do not add up.

## Run it

```sh
python attribution.py example.json
```

In the [sample](example.json), an opening 60% weight earns 8%, a 30% weight loses 4%, and cash has a 10% weight with a flat return. Weighted contributions sum to 3.60%, but the report says 3.55%. The [result](example-output.json) exposes the -5 bp residual and sets reconciled to false.

## Contract

Each position requires a unique asset identifier, opening weight and period return. Weights must be between 0 and 1 and sum exactly to 1, including cash. Returns cannot be less than -1. Supply the reported portfolio return and optionally a nonnegative reconciliation tolerance (default 0.000001).

Contribution equals opening weight × total return. Residual equals reported return minus explained return. One basis point is 0.0001 in fractional units. Every contribution and the portfolio-level residual remains visible in the output.

Use matching currency, reporting boundaries and fee/dividend conventions. A portfolio with intraperiod trading or flows needs separate appropriate subperiods before applying this method. This is not Brinson attribution, multi-period linking or a diagnosis of the residual's cause.

## Development

Python 3.10+, no third-party packages. JSON strings preserve Decimal values. Feed JSON through stdin using - or provide a file like the command above. Exit 0 means the computation ran; check reconciled to decide whether to stop a reconciliation pipeline. Invalid input exits 2.

```sh
python -m unittest -v
```

Fixtures are synthetic. No network calls or order placement; not investment, legal or tax advice.

[MIT License](LICENSE).
