#!/usr/bin/env python3
"""Run spectre_scrape/google-ads-transparency-scraper for a domain and export ads to CSV."""

import argparse
import csv
import os
import sys

from apify_client import ApifyClient

CSV_FIELDS = [
    "advertiserId",
    "advertiserName",
    "creativeId",
    "adFormat",
    "firstShown",
    "lastShown",
    "daysShown",
    "landingDomain",
    "adUrl",
    "imageUrl",
    "region",
]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Export Google Ads Transparency Center ads for a domain to CSV."
    )
    parser.add_argument("domain", help="Target domain, e.g. nike.com")
    parser.add_argument("--region", default="US", help="Region code (default: US)")
    parser.add_argument(
        "--max-ads", type=int, default=5, help="Max ads per target (default: 5)"
    )
    parser.add_argument(
        "--output", default="google_ads.csv", help="Output CSV path (default: google_ads.csv)"
    )
    args = parser.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: APIFY_TOKEN environment variable is not set.", file=sys.stderr)
        sys.exit(1)

    client = ApifyClient(token)
    run_input = {
        "searchMode": "domain",
        "domains": [args.domain],
        "region": args.region,
        "maxAdsPerTarget": args.max_ads,
        "includeDetails": True,
    }

    run = client.actor("spectre_scrape/google-ads-transparency-scraper").call(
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
