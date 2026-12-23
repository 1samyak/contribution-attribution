# contribution-attribution

Reconcile single-period weighted asset return contributions with a reported portfolio return.

This zero-dependency Python tool is designed for analysts, data engineers, and developers working with explicit, local finance data. It makes no network calls, does not place orders, and is not investment, legal or tax advice.

## Quick start

Python 3.10+; no package installation required.

```sh
git clone https://github.com/1samyak/contribution-attribution.git
cd contribution-attribution
python attribution.py example.json
python -m unittest -v
```

Use `-` to read JSON from stdin. Successful output is JSON; malformed or unsupported input returns exit status 2 and a diagnostic to stderr. Decimal results are represented as strings to avoid float rounding.

## Input and output

```json
{
  "positions": [
    {
      "asset": "A",
      "weight": ".6",
      "return": ".08"
    },
    {
      "asset": "B",
      "weight": ".3",
      "return": "-.04"
    },
    {
      "asset": "cash",
      "weight": ".1",
      "return": ".00"
    }
  ],
  "reported_return": ".0355",
  "tolerance": ".0001"
}
```

The included [example output](example-output.json) is generated from this synthetic fixture.

Single period buy-and-hold decomposition: contribution = opening weight × asset total return. Portfolio reported return and all asset returns are decimal fractions over the exact same interval, currency and fee/dividend convention; include cash explicitly. If portfolio traded or received cash flows during the period, use appropriate subperiods before calling this tool. Residual = reported portfolio return minus sum of explained contributions, reported in fractional units and basis points (1 bps = .0001). A residual does not diagnose its own cause. This is not Brinson attribution or multi-period contribution linking.

## License

MIT. See [LICENSE](LICENSE).
