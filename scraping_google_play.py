from pathlib import Path

import pandas as pd
from google_play_scraper import Sort, reviews


APP_ID = "com.whatsapp"
LANG = "id"
COUNTRY = "id"
TARGET_REVIEWS = 10_000
OUTPUT_PATH = Path("data/raw/dataset_ulasan_whatsapp.csv")


def scrape_google_play_reviews(
    app_id: str = APP_ID,
    target_reviews: int = TARGET_REVIEWS,
    lang: str = LANG,
    country: str = COUNTRY,
) -> pd.DataFrame:
    """Scrape recent Google Play reviews and return them as a DataFrame."""
    result, _ = reviews(
        app_id,
        lang=lang,
        country=country,
        sort=Sort.NEWEST,
        count=target_reviews,
    )
    return pd.DataFrame(result)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = scrape_google_play_reviews()
    df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8-sig")

    print(f"Scraping selesai: {len(df)} review")
    print(f"Dataset disimpan ke: {OUTPUT_PATH}")
    print(df[["content", "score", "at"]].head())


if __name__ == "__main__":
    main()
