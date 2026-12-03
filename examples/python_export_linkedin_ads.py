#!/usr/bin/env python3
"""Run spectre_scrape/linkedin-ad-library-scraper for a company and export ads to CSV."""

import argparse
import csv
import os
import sys

from apify_client import ApifyClient

CSV_FIELDS = [
    "adId",
    "advertiserName",
    "payer",
    "format",
    "creativeType",
    "headline",
    "copy",
    "ctaText",
    "destinationUrl",
    "runStartDate",
    "runEndDate",
    "impressionsTotal",
    "detailUrl",
]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Export LinkedIn Ad Library ads for a company to CSV."
    )
    parser.add_argument("company", help="Advertiser/company name, e.g. Nike")
    parser.add_argument("--country", default="US", help="Country code (default: US)")
    parser.add_argument(
        "--max-items", type=int, default=5, help="Max ads to scrape (default: 5)"
    )
    parser.add_argument(
        "--output",
        default="linkedin_ads.csv",
        help="Output CSV path (default: linkedin_ads.csv)",
    )
    args = parser.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: APIFY_TOKEN environment variable is not set.", file=sys.stderr)
        sys.exit(1)

    client = ApifyClient(token)
    run_input = {
        "company": args.company,
        "countries": [args.country],
        "maxItems": args.max_items,
        "maxPages": 1,
        "includeDetails": True,
    }

    run = client.actor("spectre_scrape/linkedin-ad-library-scraper").call(
        run_input=run_input
    )
    items = list(client.dataset(run.default_dataset_id).iterate_items())

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        for item in items:
            writer.writerow({field: item.get(field) for field in CSV_FIELDS})

    print(f"Exported {len(items)} ads to {args.output}")


if __name__ == "__main__":
    main()
