"""Copy for Stayfile's free web tools. build.py renders it; edit text here, not in the generated HTML.

Links in text use [label](/path/) or [label](https://…).
"""

SITE = "https://mmcapitals.com"
# App Store: set APP_STORE_LIVE to True once the public page exists (APP_PAGES.md, "Download badges").
# Then the page shows the badge, the iPhone Smart App Banner and campaign-tagged links.
APP_ID = "6835373820"
APP_STORE_LIVE = False
PROVIDER_TOKEN = "127515296"
UPDATED = "2026-11-29"
UPDATED_TEXT = "29 November 2026"

EU_CALCULATOR = "https://home-affairs.ec.europa.eu/policies/schengen/border-crossing/short-stay-calculator_en"

SCHENGEN_COUNTRIES = [
    "Austria", "Belgium", "Bulgaria", "Croatia", "Czechia", "Denmark", "Estonia", "Finland", "France", "Germany",
    "Greece", "Hungary", "Iceland", "Italy", "Latvia", "Liechtenstein", "Lithuania", "Luxembourg", "Malta",
    "Netherlands", "Norway", "Poland", "Portugal", "Romania", "Slovakia", "Slovenia", "Spain", "Sweden", "Switzerland",
]

CALCULATOR = {
    "path": "/stayfile/schengen-calculator/",
    "campaign": "web-schengen-calculator",
    "title": "Schengen Calculator 90/180: Days Left & When to Return",
    "description": "Free Schengen 90/180 calculator for several trips. See days used, days left, the last day you can stay and when you can return. Dates stay in your browser.",
    "h1": "Schengen calculator for the 90/180-day rule",
    "lead": "Add your trips to see how many of your 90 days are used, how long you can stay and when you can come back. Your dates stay in this browser.",
    "tool": {
        "title": "Your trips",
        "hint": "Enter every stay in the Schengen area from the last 180 days and any trips you plan. The entry day and the exit day both count.",
        "noscript": "This calculator needs JavaScript. The European Commission has an [official short-stay calculator](%s)." % EU_CALCULATOR,
    },
    "sections": [
        {
            "id": "how-it-works",
            "title": "How the 90/180 rule works",
            "paras": [
                "Visitors without a residence permit or long-stay visa may spend at most 90 days in the Schengen area in any 180-day period. The period is not a fixed half-year. For every day you are there, you look back 180 days, that day included, and count the days you spent in the area. The count must not go above 90.",
                "Nothing resets when you leave or on 1 January. Each day you spent drops out of the count 180 days later, one day at a time. That is why days come back gradually after a long stay.",
                "Example: you enter on 1 January 2027 and stay until 31 March. That is 90 days, so you have to leave. Your first day drops out on 30 June, which is the first day you can return, and from then on a full 90 days is open again because the old days drop out as fast as you add new ones.",
            ],
        },
        {
            "id": "counting",
            "title": "How to count your days",
            "list": [
                "The day you enter and the day you leave both count, even for a few hours.",
                "A day counts once, however many Schengen countries you are in.",
                "Airside transit without passing border control does not count.",
                "Days under a residence permit or long-stay visa from a Schengen country do not count.",
                "A short-stay visa can allow fewer than 90 days. The visa sticker sets your limit.",
            ],
        },
        {
            "id": "countries",
            "title": "Which countries count",
            "paras": ["The Schengen area has 29 countries. Time in any of them goes into the same count:"],
            "countries": True,
            "after": [
                "Days in Monaco, San Marino and Vatican City count too, because they have open borders with France and Italy. Days in Bulgaria and Romania count from 31 March 2024.",
                "Ireland and Cyprus are in the EU but not in the Schengen area, so days there do not count. The same goes for the United Kingdom, Albania, Serbia, Montenegro and Turkey.",
            ],
        },
        {
            "id": "who",
            "title": "Who the rule applies to",
            "paras": [
                "The rule covers people who are not citizens of an EU country, Iceland, Liechtenstein, Norway or Switzerland. That includes visa-free visitors with a passport from the United Kingdom, the United States, Canada, Australia or New Zealand, and travellers on a short-stay Schengen visa.",
                "Since 10 April 2026 the EU Entry/Exit System records every entry and exit at the border and counts the days for you. Passport stamps are no longer the record, so a miscount shows up at the next border check.",
            ],
        },
    ],
    "faq_title": "Questions about the 90/180 rule",
    "faq": [
        ("How do I count my 90 days in Europe?",
         "Pick the day you want to check and look back 180 days, including that day. Count every day you were in the Schengen area in that period, entry and exit days included. If the total is 90 or less, you are within the rule on that day. The calculator above does this for every day of your trips."),
        ("When do my 90 days reset?",
         "They do not reset on a fixed date. Each day you spent in the Schengen area drops out of the count 180 days later. After a short trip your days come back a few at a time; after 90 days in a row they come back one per day, starting 180 days after you entered."),
        ("After 90 days in the Schengen area, when can I return?",
         "If you stayed 90 days in a row, you can return 180 days after the day you entered, after 90 full days outside. If your 90 days were spread over several trips, the date depends on when the oldest days drop out. Enter the trips above and read the line “A full 90-day stay is possible again from”."),
        ("How many days can I stay in Europe in a year?",
         "About half the year. You can spend at most 90 days in any 180-day period and never more than 90 days in a row. A pattern of 90 days in, 90 days out, 90 days in is allowed."),
        ("How many days can a UK passport holder stay in Europe?",
         "Up to 90 days in any 180-day period across the whole Schengen area, without a visa. This has applied to British citizens since 1 January 2021. The same limit applies to visa-free visitors from the United States, Canada and Australia."),
        ("Does the 90/180 rule apply to Ireland, Cyprus or Switzerland?",
         "Ireland and Cyprus are not in the Schengen area, so days there do not count and each country has its own limit. Switzerland is in the Schengen area although it is not in the EU, so days there count."),
        ("Does the rule apply to EU citizens or Irish passport holders?",
         "No. Citizens of EU countries, including Ireland, and of Iceland, Liechtenstein, Norway and Switzerland have free movement and are not limited to 90 days in 180."),
        ("What happens if I overstay the 90 days?",
         "Each country decides. An overstay can lead to a fine, an order to leave and an entry ban for the whole Schengen area, and the Entry/Exit System records it. Even one day counts as an overstay. If a cancelled flight or illness keeps you there, contact the immigration office of the country you are in before your days run out."),
        ("Can I check several trips and plan a future one?",
         "Yes. Add one row for each past or planned stay. Under “Plan a trip”, enter the number of days you want to stay, and the calculator gives the earliest entry date that fits with all your other trips."),
        ("Is this the official Schengen calculator?",
         "No. This is a free tool from the makers of Stayfile, and its counting is tested against results from the European Commission's calculator. The [official short-stay calculator](%s) is on the Commission's website. The border officer's decision is what counts at the border." % EU_CALCULATOR),
    ],
    "app": {
        "title": "Stayfile for iPhone",
        "text": "Stayfile keeps this count without typing in trips. It notes which country you are in each day, warns you before you reach 90 days and exports your days as a PDF. It also counts 183-day tax rules and US state days.",
        "soon": "Coming to the App Store.",
        "link": "About Stayfile",
        "badge_alt": "Download Stayfile on the App Store",
    },
    "fine": "This calculator counts days. It is not legal advice, and it cannot know about visas, residence permits or bilateral agreements that change your limit. Rules checked on %s." % UPDATED_TEXT,
}
