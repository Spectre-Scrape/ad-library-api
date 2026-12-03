#!/usr/bin/env node
"use strict";

const { ApifyClient } = require("apify-client");

async function main() {
  const [, , actorId, rawInput] = process.argv;
  if (!actorId || !rawInput) {
    console.error(
      'Usage: node node_run_actor.js <actor-id> \'<json-input>\'\n' +
        'Example: node node_run_actor.js spectre_scrape/linkedin-ad-library-scraper \'{"company":"Nike","maxItems":3}\''
    );
    process.exit(1);
  }

  const token = process.env.APIFY_TOKEN;
  if (!token) {
    console.error("Error: APIFY_TOKEN environment variable is not set.");
    process.exit(1);
  }

  let input;
  try {
    input = JSON.parse(rawInput);
  } catch (err) {
    console.error(`Error: Invalid JSON input: ${err.message}`);
    process.exit(1);
  }

  const client = new ApifyClient({ token });
  const run = await client.actor(actorId).call(input);
  const { items } = await client.dataset(run.defaultDatasetId).listItems();
  console.log(JSON.stringify(items, null, 2));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
