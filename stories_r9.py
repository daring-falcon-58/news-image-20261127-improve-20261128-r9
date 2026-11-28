# stories_r9.py — the 50 stories of Friday 27 November 2026 (round 9)
# Every story happened or was first reported on Friday 27 November 2026.
# New vs r8: 3 stories (Pacific Archer, Yemen Taiz, Indonesia mine call-off).
# Fields: 17-tag taxonomy defined here; places: distinct dateline places.

BIG = [
    # headline, deck, place, field, region tag
    ("EU SUMMIT: NO DEAL",
     "No deal on \u20ac1.58tn budget or \u20ac45bn loan; 24 of 27 back it. Resume Dec 17\u201318.",
     "Brussels", "Politics", "EUROPE"),
    ("GAZA: 19 KILLED IN 48H",
     "Strikes go on despite the ceasefire; toll since it began 1,705; total 74,772.",
     "Gaza City", "Conflict", "MIDDLE EAST"),
    ("WALL ST CLOSES UP",
     "Dow 50,775 +1.2%, S&P 7,298 +1.6%, Nasdaq 24,130 +2.3%. Best week since 2022.",
     "New York", "Markets", "USA"),
    ("ASIA SURGES",
     "Kospi +4.3%, Nikkei +2.1%, Shanghai +3.7%, Hang Seng +2.1% at the close.",
     "Shanghai", "Markets", "ASIA"),
    ("NZ COALITION 65\u201365",
     "Final count: coalition one seat short of a majority. Opportunity is kingmaker.",
     "Wellington", "Elections", "OCEANIA"),
    ("BLACK FRIDAY $9.7BN",
     "Online sales hit $9.7bn by 6:30pm ET, +12.8% on last year; on track for $13bn+.",
     "New York", "Economy", "USA"),
]

MID = [
    # icon letter, headline, deck, place, field
    ("E", "ECB: DE COS TO LEAD", "Spain's de Cos tipped as next ECB president.",
     "Frankfurt", "Monetary"),
    ("D", "DRONE OVER LATVIA", "Unidentified drone enters Latvian airspace.",
     "Riga", "Conflict"),
    ("R", "RUSSIA FIRES 155 DRONES", "110 downed; 1 killed, 9 hurt.",
     "Kyiv", "Conflict"),
    ("Z", "ZELENSKY TO BBC", "US 'too focused' on Middle East, he says.",
     "London", "Diplomacy"),
    ("T", "TESLA FILES TO BUY EMAG", "German cartel filing.",
     "Berlin", "Business"),
    ("T", "TOKYO CPI 2.9%", "16-month high; BOJ hike case grows.",
     "Tokyo", "Monetary"),
    ("I", "INDIA\u2013US DEAL NEAR", "Deal nearing completion, says Goyal.",
     "New Delhi", "Trade"),
    ("C", "CHINA PROFITS", "Up 20.1% y/y in Oct, fastest in 5 months.",
     "Beijing", "Economy"),
    ("K", "KOREA SENDS 6 HOME", "Seoul repatriates 6 North Koreans by sea.",
     "Seoul", "Diplomacy"),
    ("G", "GOLD $3,639", "Silver $43.17; late print 19:10 UTC.",
     "London", "Markets"),
    ("B", "BEARS 39\u201335 LIONS", "Williams TD with 3 seconds left, Fri UTC.",
     "Detroit", "Sport"),
    ("H", "HAMAS SON SURVIVES", "Hamas chief's last surviving son escapes dawn strike; family hurt.",
     "Gaza City", "Conflict"),
    ("C", "8 DEAD ON CANARY BOAT", "Boat with ~100 rescued off El Hierro; Fri toll 8 (Sat update: 14).",
     "El Hierro", "Migration"),
    ("N", "NIGERIA: 17 KILLED", "Gunmen raid Plateau village; police confirm 17 dead, 4 hurt (residents say 19).",
     "Plateau", "Conflict"),
    ("F", "FLOTILLA TURNS BACK", "Libya-bound Russian convoy reverses after Ukraine sinks warship.",
     "Mediterranean", "Conflict"),
    ("U", "US DISABLES BLOCKADE SHIP", "Pacific Archer hit in Gulf of Oman; 15th ship disabled.",
     "Gulf of Oman", "Conflict"),
]

LISTED = [
    # text, place, field
    ("Spain votes Sunday \u2014 campaign ends Friday", "Madrid", "Elections"),
    ("Abu Dhabi talks end with no breakthrough", "Abu Dhabi", "Diplomacy"),
    ("Trump backs Iraq PM's drive for state control", "Baghdad", "Politics"),
    ("Bitcoin ~$61,600 as ~$7bn of options expire today", "New York", "Markets"),
    ("Amazon workers strike in 20+ countries on Black Friday", "Seattle", "Labour"),
    ("Hunger to worsen in 16 hotspots \u2014 FAO/WFP", "Rome", "Health"),
    ("Erdogan ratifies Turkey's Mecca defence pact", "Ankara", "Politics"),
    ("Eurozone sentiment falls to 95.8, lowest since June", "Brussels", "Monetary"),
    ("Sensex closes \u2212989 at 83,339; Nifty \u22121.07%", "Mumbai", "Markets"),
    ("Poland signs $300m Palantir AI deal", "Warsaw", "Business"),
    ("Italy edge Fiji 23\u201321 in rugby playoff", "Suva", "Sport"),
    ("Brazil stun USA 92\u201388 in FIBA qualifier", "Rio de Janeiro", "Sport"),
    ("France CPI 2.9%: inflation cools in November", "Paris", "Monetary"),
    ("Spain CPI 4.1%: inflation falls in November", "Madrid", "Monetary"),
    ("German parliament passes \u20ac556bn 2027 budget", "Berlin", "Politics"),
    ("CPTPP opens accession talks with UAE, Indonesia, Philippines", "London", "Trade"),
    ("Kenya ex-governor Obado jailed 25 years for murder", "Nairobi", "Courts"),
    ("Mexico files complaint over DEA tip line", "Mexico City", "Diplomacy"),
    ("FTSE 100 posts best week in 8 months, +3.4%", "London", "Markets"),
    ("NBA Cup: Spurs 99\u201396 Lakers, reach quarter-finals", "Los Angeles", "Sport"),
    ("Copper jumps 6.5% intraday, most since January", "London", "Markets"),
    ("Hackers breach USAF Cloud One platform \u2014 Reuters", "Washington", "Tech"),
    ("OR Tambo airport power cut hits domestic flights", "Johannesburg", "Business"),
    ("Johannesburg picks Mashaba as mayor in ANC deal", "Johannesburg", "Politics"),
    ("US pushed Venezuela, Iraq to quit OPEC, Reuters", "Caracas", "Energy"),
    ("Brent ~$96.56 \u2014 WTI $85.15; OPEC+ meets Sunday", "London", "Markets"),
    ("Yemen: 11 killed in Taiz strike; Houthis say Saudi hit, blame disputed", "Taiz", "Conflict"),
    ("Indonesia mine search called off \u2014 14 missing, 13 dead, Pongkor", "Bogor", "Disaster"),
]

TIMELINE = [
    ("00:30", "EU NO DEAL"), ("02:33", "ASIA OPENS"), ("04:44", "6 KOREANS HOME"),
    ("08:00", "155 DRONES"), ("12:15", "NIGERIA 17 KILLED"), ("13:21", "TESLA FILES"),
    ("14:30", "WALL ST OPENS"), ("19:10", "GOLD $3,639"), ("21:00", "WALL ST CLOSES"),
    ("23:30", "BLACK FRIDAY $9.7BN"),
]

# Map pins: (label, lon, lat, label dx, dy) — dx/dy in px from pin, label anchored left
PINS = [
    ("NEW YORK", -74.0, 40.7, 6, -16),
    ("BRUSSELS", 4.35, 50.85, 6, -16),
    ("GAZA CITY", 34.47, 31.5, 6, -16),
    ("LAGOS", 3.38, 6.45, 6, 8),
    ("GULF OF OMAN", 58.5, 24.5, 6, 8),
    ("SHANGHAI", 121.47, 31.23, 6, -16),
    ("WELLINGTON", 174.78, -41.29, -92, -16),
]

DATE_CHECK = ("Altria/Imperial bid (Thu) \u00b7 Binance recovery (Thu) \u00b7 US chip curbs (Thu) \u00b7 "
              "Kuwait strike (Thu) \u00b7 Jazan refinery (Thu) \u00b7 Thanksgiving storm (Thu) \u00b7 "
              "Cairo fire (Wed) \u00b7 SpaceX satellites (25 Nov) \u00b7 birthright ruling (Wed 25 Nov) \u00b7 "
              "Section 301 tariffs (Wed) \u00b7 Hormuz mine claims (Thu) \u00b7 Trump GDP probe (Thu) \u00b7 "
              "Black Friday final $13.1bn (Sat; Fri figure is $9.7bn).")

NOT_THIS_DAY = ("NOT THIS DAY: the Kuwait drone strike \u00b7 the Jazan refinery hit \u00b7 "
                "the Cairo fire \u00b7 US chip curbs \u2014 all 25\u201326 Nov. None of them lead here.")


def check_counts():
    stories = len(BIG) + len(MID) + len(LISTED)
    places = {r[2] for r in BIG} | {r[3] for r in MID} | {r[1] for r in LISTED}
    fields = {r[3] for r in BIG} | {r[4] for r in MID} | {r[2] for r in LISTED}
    assert stories == 50, f"stories {stories} != 50"
    assert len(places) == 38, f"places {len(places)} != 38: {sorted(places)}"
    assert len(fields) == 17, f"fields {len(fields)} != 17: {sorted(fields)}"
    assert len(TIMELINE) == 10 and len(PINS) == 7 and len(LISTED) == 28 and len(MID) == 16
    return stories, len(places), len(fields)


if __name__ == "__main__":
    print(check_counts())
