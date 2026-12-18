import json
import urllib.request

URL = "https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL"

def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = json.loads(resp.read().decode("utf-8"))

    stocks = []
    date_str = ""
    for row in raw:
        code = str(row.get("Code", "")).strip()
        name = str(row.get("Name", "")).strip()
        closing_raw = str(row.get("ClosingPrice", "")).replace(",", "").strip()
        change_raw = str(row.get("Change", "")).strip()
        if not code or not closing_raw:
            continue
        try:
            close_val = float(closing_raw)
        except ValueError:
            continue
        stocks.append({
            "code": code,
            "name": name,
            "close": close_val,
            "change": change_raw,
        })

    if raw and isinstance(raw[0], dict):
        date_str = str(raw[0].get("Date", "")).strip()

    payload = {
        "source": "TWSE STOCK_DAY_ALL",
        "date": date_str,
        "stocks": stocks,
    }

    with open("prices.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(f"Saved {len(stocks)} stocks to prices.json (date={date_str})")

if __name__ == "__main__":
    main()
