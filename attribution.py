"""Reconcile single-period weighted asset return contributions with a reported portfolio return."""
import argparse
import json
import math
import sys
from datetime import date
from decimal import Decimal, InvalidOperation

def num(x):
    if isinstance(x, bool) or x is None:
        raise ValueError("expected a finite number")
    try:
        d = Decimal(str(x))
    except (InvalidOperation, ValueError):
        raise ValueError(f"invalid number: {x!r}") from None
    if not d.is_finite():
        raise ValueError("expected a finite number")
    return d

def iso(s):
    if not isinstance(s, str):
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    d = date.fromisoformat(s)
    if d.isoformat() != s:
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    return d

def unique_keys(mapping):
    out = {}
    for k, v in mapping:
        if k in out:
            raise ValueError(f"duplicate JSON key: {k}")
        out[k] = v
    return out

def analyze(data):
    rows=data["positions"]
    if not rows:raise ValueError("positions required")
    seen=set(); result=[]
    for row in rows:
        asset=row["asset"]
        if not isinstance(asset,str) or not asset or asset in seen:raise ValueError("asset identifiers must be unique")
        seen.add(asset)
        w=num(row["weight"]); r=num(row["return"])
        if not 0<=w<=1 or r<-1:raise ValueError("long-only fraction weight and return >= -1 required")
        result.append({"asset":asset,"weight":w,"return":r,"contribution":w*r})
    if sum(x["weight"] for x in result)!=1:raise ValueError("start weights must sum exactly to one, including cash")
    weighted=sum(x["contribution"] for x in result)
    reported=num(data["reported_return"])
    if reported<-1:raise ValueError("reported_return below -100%")
    tolerance=num(data.get("tolerance","0.000001"))
    if tolerance<0:raise ValueError("nonnegative tolerance required")
    residual=reported-weighted
    return {"positions":result,"explained_return":weighted,"reported_return":reported,
            "residual_return":residual,"residual_bps":residual*10000,"reconciled":abs(residual)<=tolerance}

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.strip())
    p.add_argument("input", help="JSON path, or - for stdin")
    args = p.parse_args(argv)
    try:
        if args.input == "-":
            data = json.load(sys.stdin, object_pairs_hook=unique_keys)
        else:
            with open(args.input, encoding="utf-8") as f:
                data = json.load(f, object_pairs_hook=unique_keys)
        result = analyze(data)
        print(json.dumps(result, indent=2, sort_keys=True, default=str, allow_nan=False))
        return 0
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, ArithmeticError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
