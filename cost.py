"""Estimate ApiClo text-model cost from the public catalog."""
import argparse
from decimal import Decimal
import json
from urllib.request import urlopen

PRICING_URL = "https://apiclo.com/pricing.json"
MILLION = Decimal(1_000_000)


def nonnegative(text):
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError("Token counts must be nonnegative")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", help="Exact model ID from the public catalog")
    parser.add_argument("--input", type=nonnegative, default=0, help="Ordinary input tokens")
    parser.add_argument("--read", type=nonnegative, default=0, help="Cached input tokens")
    parser.add_argument("--write", type=nonnegative, default=0, help="Cache-write tokens (default TTL)")
    parser.add_argument("--write-1h", type=nonnegative, default=0, help="One-hour cache-write tokens")
    parser.add_argument("--output", type=nonnegative, default=0)
    args = parser.parse_args()

    with urlopen(PRICING_URL, timeout=15) as response:
        catalog = json.load(response)
    model = next((item for item in catalog["models"] if item["model"] == args.model), None)
    if model is None:
        parser.error("Model ID not found in the public text-model catalog")

    categories = [
        ("Input", args.input, "input_usd"),
        ("Cache read", args.read, "cache_read_usd"),
        ("Cache write", args.write, "cache_write_usd"),
        ("Cache write (1h)", args.write_1h, "cache_write_1h_usd"),
        ("Output", args.output, "output_usd"),
    ]
    total = Decimal(0)
    for label, count, field in categories:
        if count == 0:
            continue
        raw_price = model.get(field)
        if not raw_price:
            parser.error(f"The catalog has no separate {label.lower()} rate for this model")
        rate = Decimal(raw_price.replace("$", "").strip())
        subtotal = rate * count / MILLION
        total += subtotal
        print(f"{label}: {count:,} tokens x ${rate}/M = ${subtotal:.6f}")

    print(f"Model: {model['model']}")
    print(f"Catalog timestamp: {catalog.get('generated_at', 'unknown')}")
    print(f"Estimated total: ${total:.6f}")


if __name__ == "__main__":
    main()

