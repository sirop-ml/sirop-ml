import json
import urllib.error
import urllib.request
from datetime import datetime, timezone

API_URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd"


def get_crypto_prices() -> dict:
    req = urllib.request.Request(
        API_URL,
        headers={"Accept": "application/json", "User-Agent": "readme-crypto-tracker/1.0"},
    )
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))


def format_usd(value: float | int) -> str:
    return f"${value:,.2f}" if isinstance(value, float) else f"${value:,}"


def main() -> None:
    try:
        prices = get_crypto_prices()
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Не удалось получить курсы криптовалют: {exc}") from exc

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    readme_content = f"""### Привет! Я разработчик Rust, C-подобных ЯП.

Занимаюсь созданием ботов, парсеров и автоматизацией процессов.

#### Стек технологий
* **Языки:** Python, C++, SQL, Bash, Rust, C-подобные
* **Инструменты:** Docker, Linux, Git, GitHub Actions

#### Автоматический трекер рынка (обновляется через GitHub Actions)

| Актив | Цена (USD) |
| :--- | :--- |
| **Bitcoin (BTC)** | {format_usd(prices["bitcoin"]["usd"])} |
| **Ethereum (ETH)** | {format_usd(prices["ethereum"]["usd"])} |
| **Solana (SOL)** | {format_usd(prices["solana"]["usd"])} |

*Последнее обновление: {now}*
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)


if __name__ == "__main__":
    main()
