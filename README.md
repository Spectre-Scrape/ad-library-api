# Ad Library API & Export: Google Ads Transparency Center, LinkedIn Ad Library, TikTok Creative Center, Meta

Examples, input schemas, and sample outputs for exporting public ad data via four Apify actors maintained by `spectre_scrape`.

| Platform | What you get | Actor link |
| :--- | :--- | :--- |
| Google Ads Transparency Center | Advertiser IDs, creative IDs, formats, first/last shown dates, landing domains, media URLs, regions | [spectre_scrape/google-ads-transparency-scraper](https://apify.com/spectre_scrape/google-ads-transparency-scraper) |
| LinkedIn Ad Library | Ad IDs, advertiser, payer, format, copy, CTA, destination URL, run dates, impressions, targeting | [spectre_scrape/linkedin-ad-library-scraper](https://apify.com/spectre_scrape/linkedin-ad-library-scraper) |
| TikTok Ad Library (only; does not cover TikTok Creative Center) | TikTok Ad Library results by keyword, country, ad type, and publication window | [spectre_scrape/tiktok-ads-scraper-v2](https://apify.com/spectre_scrape/tiktok-ads-scraper-v2) |
| Meta Ad Library (Facebook & Meta) | Meta Ad Library ads by search query, active status, and country code | [spectre_scrape/facebook-ads-library-scraper](https://apify.com/spectre_scrape/facebook-ads-library-scraper) |

## Google Ads Transparency Center export

Returns ad records from the Google Ads Transparency Center including `advertiserId`, `advertiserName`, `creativeId`, `adFormat`, `firstShown`, `lastShown`, `daysShown`, `landingDomain`, `adUrl`, `imageUrl`, `mediaUrls`, and `regionsShown`.

Main input fields: `searchMode` (string, default `"domain"`, enum `domain | advertiserId | keyword | url`), `domains` (array), `advertiserIds` (array), `keywords` (array), `startUrls` (array), `region` (string, default `"US"`), `adFormat` (string, default `"ALL"`, enum `ALL | IMAGE | VIDEO | TEXT`), `startDate` (string), `endDate` (string), `maxAdsPerTarget` (integer, default `50`), `maxAdvertisersPerQuery` (integer, default `5`), `includeDetails` (boolean, default `false`), `onlyNewAds` (boolean, default `false`), and `proxyConfiguration` (object, residential proxy default).

```json
{
  "advertiserId": "AR16735076323512287233",
  "advertiserName": "Nike, Inc.",
  "creativeId": "CR10998187394125004801",
  "adFormat": "Image",
  "firstShown": "2026-11-29T08:03:28.000Z",
  "lastShown": "2026-12-03T11:44:11.000Z",
  "daysShown": 4,
  "landingDomain": "nike.com",
  "adUrl": "https://adstransparency.google.com/advertiser/AR16735076323512287233/creative/CR10998187394125004801?region=US",
  "imageUrl": "https://tpc.googlesyndication.com/archive/simgad/5712559295788392283",
  "mediaUrls": [
    "https://tpc.googlesyndication.com/archive/simgad/5712559295788392283",
    "https://tpc.googlesyndication.com/archive/simgad/5942382283710853344"
  ],
  "regionsShown": [
    {
      "regionId": 2840,
      "region": "United States",
      "date": "2026-12-03"
    }
  ],
  "region": "US"
}
```

## LinkedIn Ad Library export

Returns LinkedIn Ad Library records including `adId`, `detailUrl`, `advertiserName`, `payer`, `format`, `creativeType`, `headline`, `copy`, `ctaText`, `destinationUrl`, `runStartDate`, `runEndDate`, `impressionsTotal`, `impressionsByCountry`, and `targeting`.

Main input fields: `startUrls` (array), `company` (string), `keyword` (string), `payer` (string), `countries` (array, default `["US"]`), `dateOption` (string, default `"ALL"`, enum `ALL | last-30-days | current-month | current-year | last-year | custom-date-range`), `startDate` (string), `endDate` (string), `impressionsMin` / `impressionsMax` (integer), `includedTargeting` / `excludedTargeting` (array), `sortOrder` (string, default `"DESCENDING"`), `maxItems` (integer, default `100`), `maxPages` (integer, default `5`), `includeDetails` (boolean, default `true`), and `proxyConfiguration` (object, default `{"useApifyProxy": true}`).

```json
{
  "adId": "732489586",
  "detailUrl": "https://www.linkedin.com/ad-library/detail/732489586",
  "advertiserName": "Nike",
  "advertiserProfileUrl": "https://www.linkedin.com/company/2029",
  "payer": "Appcast, Inc",
  "format": "Follow Company Ad",
  "creativeType": "FOLLOW_COMPANY_V2",
  "headline": null,
  "copy": null,
  "ctaText": null,
  "destinationUrl": null,
  "runStartDate": "2025-07-04",
  "runEndDate": "2026-05-31",
  "impressionsTotal": "500k-1M",
  "impressionsByCountry": [
    {
      "country": "United States",
      "share": 74
    },
    {
      "country": "India",
      "share": 21
    },
    {
      "country": "China",
      "share": 5
    }
  ],
  "targeting": [
    {
      "category": "Location",
      "includes": [
        "Hilversum",
        "Shanghai",
        "China",
        "Karnataka",
        "India",
        "Oregon",
        "United States",
        "Los Angeles Metropolitan Area"
      ],
      "excludes": [],
      "targeted": null,
      "excluded": null
    }
  ]
}
```

## TikTok Ad Library export

Covers the TikTok Ad Library only (does not cover TikTok Creative Center). Searches ads by keyword, target country, ad type, and publication window.

Main input fields: `keyword` (string), `targetCountry` (string, default `"All countries"`), `adType` (string, default `"All ad types"`), `publishedDaysAgo` (integer, default `30`), `maxAds` (integer, default `20`), and `proxyConfiguration` (object, default `{"useApifyProxy": true}`).

No sample output is included because the test run failed (`page.goto: net::ERR_NETWORK_CHANGED at https://library.tiktok.com/ads`).

## Meta Ad Library export

Extracts ads from the Meta Ad Library without login or cookies, accepting either search URLs or keywords.

Main input fields: `searchQueries` (array, default Meta Ad Library keyword URL), `maxAds` (integer, default `100`), `activeStatus` (string, default `"all"`, enum `all | active | inactive`), `countryCode` (string, default `"ALL"`), and `proxyConfiguration` (object, residential proxy default).

No sample output is included because the test run failed (`Request blocked - received 403 status code`; residential proxy required).

## Quickstart (Python)

```bash
pip install apify-client
export APIFY_TOKEN="your_apify_token"
```

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("spectre_scrape/linkedin-ad-library-scraper").call(
    run_input={
        "company": "Nike",
        "countries": ["US"],
        "maxItems": 3,
        "maxPages": 1,
        "includeDetails": True,
    }
)

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("adId"), item.get("advertiserName"), item.get("impressionsTotal"))
```

## Quickstart (JavaScript)

```bash
npm install apify-client
export APIFY_TOKEN="your_apify_token"
```

```javascript
const { ApifyClient } = require("apify-client");

async function main() {
  const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
  const run = await client.actor("spectre_scrape/linkedin-ad-library-scraper").call({
    company: "Nike",
    countries: ["US"],
    maxItems: 3,
    maxPages: 1,
    includeDetails: true,
  });

  const { items } = await client.dataset(run.defaultDatasetId).listItems();
  console.log(items);
}

main();
```

## License

MIT
