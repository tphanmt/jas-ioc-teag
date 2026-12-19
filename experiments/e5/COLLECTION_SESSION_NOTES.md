# Additional collection-session access notes

The 29 exact submitted search expressions are in `inputs/source_discovery.json`.
Source URLs and source-specific access results are in `inputs/sources.json` and
`inputs/access_failures.json`. These are targeted exploratory searches, followed
by original-link retrieval, not an exhaustive archive crawl.

Additional candidate locators tried during discovery did not yield usable source
records. They are not presented as authentic historical documents:

- Vie-publique candidate `/discours/206699-declaration-de-mme-florence-parly-ministre-des-armees-sur-la-defense`: inaccessible candidate; a cited bibliography subsequently identified the distinct 206663 locator, which returned a JS/cookies wall.
- `https://planet4589.org/space/papers/luch.pdf`: inaccessible guessed candidate. The actual dated analyst page was obtained by following an index link to `/space/plots/luch.html`.
- Vie-publique public search URL for Parly 7 September 2018: inaccessible through the retrieval route.
- `https://www.fcc.report/IBFS/SAT-LOA-20170224-00021`:403. Used as discovery lead only; the original FCC notice's indexed text supplied the scoped record.
- BusinessWire's `/news/home/20200417005198/en/` route: inaccessible. Its underlying operator announcement was not counted as an independently obtained original.
- `https://investors.intelsat.com/node/16141/pdf`: redirected to SES investors rather than the original press-release PDF.
- Intelsat newsroom candidate `/newsroom/in-orbit-servicing-satellite-mev-1-successfully-launched/`: inaccessible.
- Northrop launch-release candidate `/news/releases/northrop-grumman-sends-industrys-first-satellite-life-extension-vehicle-to-space`: inaccessible.

An initial local retrieval attempt used an unavailable `requests` module and
therefore made no network request. A subsequent standard-library attempt to
fetch the FCC PDF received403; later indexed original PDF text was accessible.
No authentication, identity form, CAPTCHA or collection restriction was bypassed.
No email or provider request was submitted. Full-source historical versions and
raw physical-data access remain explicit scientific limitations.
