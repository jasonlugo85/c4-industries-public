#!/usr/bin/env python3
"""Get NYCOQ sell estimates from Jupiter's current quote-only API.

Standard-library only. Does not use a wallet, API key or private key. Makes only
GET requests to api.jup.ag. No signing, transaction creation or execution path.

Usage: python quote_nycoq_readonly.py --tokens 1000 10000
"""
import argparse
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
import json
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

NYCOQ = "BW3B9kbJCLcHET2vFN3bbhobPmNsNYqGi7dKMTwASeh1"
SOL = "So11111111111111111111111111111111111111112"
BASE_URL = "https://api.jup.ag"
MIN_REQUEST_INTERVAL = 2.1  # Keyless documented maximum is 0.5 requests/second.
MAX_SUPPLY = Decimal("1000000")
_last_request_started = 0.0


def get_json(path, params):
    global _last_request_started
    remaining = MIN_REQUEST_INTERVAL - (time.monotonic() - _last_request_started)
    if remaining > 0:
        time.sleep(remaining)
    url = BASE_URL + path + "?" + urlencode(params)
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "NYCOQ-readonly-quote/1.0"})
    _last_request_started = time.monotonic()
    observed_at = datetime.now(timezone.utc).isoformat()
    try:
        with urlopen(request, timeout=25) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")[:1500]
        raise RuntimeError(f"Jupiter HTTP {error.code}: {detail}") from error
    except (URLError, TimeoutError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Unable to verify Jupiter response: {error}") from error
    return {"url": url, "retrieved_at_utc": observed_at, "data": data}


def atomic_tokens(value):
    try:
        amount = Decimal(value)
    except InvalidOperation as error:
        raise argparse.ArgumentTypeError("Token amount must be a decimal number.") from error
    if not amount.is_finite() or amount <= 0 or amount > MAX_SUPPLY:
        raise argparse.ArgumentTypeError("Token amount must be greater than zero and no more than 1,000,000.")
    atomic = amount * 1_000_000
    if atomic != atomic.to_integral_value():
        raise argparse.ArgumentTypeError("NYCOQ amounts can have at most six decimal places.")
    return str(int(atomic))


def quote_sell(atomic):
    # Omit taker: Jupiter documents that this returns a quote with transaction:null.
    result = get_json("/swap/v2/order", {"inputMint": NYCOQ, "outputMint": SOL, "amount": atomic})
    quote = result["data"]
    if not isinstance(quote, dict):
        raise RuntimeError("Unexpected quote response format.")
    if quote.get("transaction") is not None or quote.get("taker") is not None:
        raise RuntimeError("Expected a wallet-free quote with transaction:null and taker:null.")
    if quote.get("inputMint") != NYCOQ or quote.get("outputMint") != SOL or quote.get("inAmount") != atomic:
        raise RuntimeError("Quote token or amount does not match the requested trade.")
    if not quote.get("routePlan") or not str(quote.get("outAmount", "")).isdigit() or int(quote["outAmount"]) <= 0:
        raise RuntimeError("Jupiter did not provide a usable positive-output route.")
    sol_out = Decimal(quote["outAmount"]) / 1_000_000_000
    result["summary"] = {
        "token_name": "NewYorican",
        "symbol": "NYCOQ (historically NYR)",
        "mint": NYCOQ,
        "tokens_in": str(Decimal(atomic) / 1_000_000),
        "sol_out": str(sol_out),
        "router": quote.get("router"),
        "jupiter_fee_bps": quote.get("feeBps"),
        "quote_only": True,
        "transaction_submitted": False,
        "notes": [
            "Output is an estimate, not executed sale proceeds or a guaranteed future price.",
            "A wallet-free quote does not establish token ownership, spendable balance or vesting availability.",
            "Wallet-specific network, priority and account costs are not verified by this quote.",
            "Raw priceImpact fields can be unreliable when the token has no Jupiter USD price; do not display them as measured slippage."
        ]
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokens", nargs="+", type=atomic_tokens, default=["1000000000"], help="One or more NYCOQ quantities, e.g. --tokens 1000 10000")
    args = parser.parse_args()
    output = {
        "read_only": True,
        "documentation": "https://developers.jup.ag/docs/swap",
        "quotes": []
    }
    failed = False
    for atomic in args.tokens:
        try:
            output["quotes"].append(quote_sell(atomic))
        except RuntimeError as error:
            output["quotes"].append({"tokens_in": str(Decimal(atomic)/1_000_000), "error": str(error)})
            failed = True
    # Price conversion is separate from quoting; missing NYCOQ USD price must not
    # turn into a zero-price claim or prevent displaying a successful SOL quote.
    try:
        price = get_json("/price/v3", {"ids": SOL})
        sol_usd = Decimal(str(price["data"][SOL]["usdPrice"]))
        if not sol_usd.is_finite() or sol_usd <= 0:
            raise RuntimeError("SOL price response is not a positive finite price.")
        output["sol_price_snapshot"] = price
        for item in output["quotes"]:
            if "summary" in item:
                item["summary"]["estimated_usd_at_sol_snapshot"] = str(Decimal(item["summary"]["sol_out"]) * sol_usd)
    except (RuntimeError, KeyError, TypeError, InvalidOperation) as error:
        output["sol_price_error"] = str(error)
    print(json.dumps(output, indent=2))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
