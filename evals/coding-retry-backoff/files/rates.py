import json
import urllib.request

API_URL = "https://rates.example.com/latest"


def fetch_rates(base="USD"):
    with urllib.request.urlopen(f"{API_URL}?base={base}", timeout=5) as resp:
        return json.load(resp)["rates"]


def convert(amount, target, base="USD"):
    return round(amount * fetch_rates(base)[target], 2)
