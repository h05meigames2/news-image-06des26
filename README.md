# The World in One Day — Sunday 6 December 2026

One image that sums up the world's news of Sunday 6 December 2026,
drawn by `draw_frontpage.py` (pure Pillow, deterministic) from news
first reported that day.

## What's on the front page

- **Lead — United States:** former US Army Major Nidal Hasan executed by
  firing squad at Fort Hood, Texas, for the 2009 shooting that killed 13
  people; the first US military execution since 1961.
- **China:** a truck fire inside an expressway tunnel in Fujian killed 26
  people trapped inside.
- **Middle East:** the Saudi-led coalition launched a "decisive military
  response" to Houthi attacks, as the Houthis threatened Riyadh.
- **Pakistan:** militants attacked Barrick's Reko Diq copper-gold mine in
  Balochistan; eight hostages died (an Australian and two South Africans
  among them) and all seven gunmen were killed.
- **China / space:** Reuters reported China tested a satellite-based
  missile interception in October, a first of its kind.
- **Ukraine war:** the MI6 chief said more than 600,000 Russian troops
  have been killed since the full-scale invasion began.
- **Also today:** Trump names Mike Waltz White House press secretary;
  Nvidia delays its quarterly filing over internal-control lapses; OpenAI
  and Anthropic warn of weaknesses in internet cryptography; Luigi
  Mangione asks a judge for a 25-year maximum sentence.

Sources: BBC, Reuters, Japan Today, SCMP, The Verge.

## Run

```sh
python3 draw_frontpage.py   # regenerates entry.png (1024x1024)
python3 main.py             # copies entry.png to $MAKEFUN_OUTPUT_DIR
```

## Files

- `draw_frontpage.py` — draws the whole front page from the news data
- `main.py` — copies `entry.png` to the output directory
- `entry.png` — the image (1024x1024 PNG)
