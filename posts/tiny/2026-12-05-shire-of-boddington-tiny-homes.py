BODY = """
<h2>The Shire's tiny house policy</h2>
<p>The Shire of Boddington has Local Planning Policy 21 for tiny houses on wheels. It defines a tiny house as a home of <strong>50 m² or less</strong>, built on a wheeled trailer base from normal house materials, lived in permanently, and designed to look like a regular home. Buses, vans, sea containers, caravans, yurts, dongas and park homes don't count. Fixed tiny homes on foundations are assessed as normal houses instead. See <a href="/wheels-vs-fixed-tiny-home">wheels vs fixed tiny homes</a>.</p>

<h2>Planning approval is always needed</h2>
<ul>
<li>Every tiny house needs development approval.</li>
<li>On its own lot, it's treated as a <strong>single house</strong>.</li>
<li>On a lot with an existing house, it's treated as a <strong>granny flat</strong> (ancillary dwelling).</li>
<li>Two or more on one lot is a "tiny house community", assessed like grouped dwellings.</li>
<li>If the approved tiny house leaves and comes back within two years, the approval still stands. A different tiny house needs a new approval.</li>
</ul>

<h2>Which zones</h2>
<p>A single tiny house can be approved on Residential, Rural-Residential, Rural Smallholding, Rural, Commercial, Environmental Conservation and Special Use lots.</p>

<h2>What it needs</h2>
<ul>
<li>Meet the single house setback, open space, height and site area rules for the zone, or sit inside the building envelope on rural lots.</li>
<li>At least <strong>one car bay</strong> per tiny house.</li>
<li>An approved effluent system, power (off-grid solar is fine) and drinking water.</li>
<li>A BAL assessment if in a bushfire-prone area. It's treated like any other home for bushfire rules.</li>
<li>Decks, carports or patios are allowed within site cover limits, no higher than the tiny house. Fixed ones need a building permit.</li>
</ul>
<p>The Shire won't support proposals that clear significant trees or vegetation.</p>

<h2>Communities and holiday stays</h2>
<p>Tiny house communities need a management plan covering shared facilities, noise, waste, traffic and bushfire. Tiny houses can also be approved for short-stay tourism with a management plan and on-site parking. Thinking of renting yours out? Read <a href="/rent-out-tiny-home-wa">renting out a tiny home</a>. For short stays under the state caravan rules, use the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>.</p>
"""

FAQS = [
    ("Can I live in a tiny house on wheels in Boddington?",
     "Yes, with development approval under the Shire's Local Planning Policy 21."),
    ("How big can a tiny house be in Boddington?",
     "The policy covers tiny houses on wheels of 50 m² or less."),
    ("Can I put a tiny house next to my house in Boddington?",
     "Yes. On a lot with an existing house it's assessed as a granny flat and still needs development approval."),
    ("Can I rent out a tiny house in Boddington?",
     "Tiny houses can be approved for short-stay tourism with a management plan and on-site parking."),
]


def page(S):
    return {"path": "shire-of-boddington-tiny-homes.html", "published": "2026-12-05", "type": "Council guide", "icon": "pin",
            "card": "Shire of Boddington tiny home rules: Local Planning Policy 21, 50 m² tiny houses on wheels, zones allowed, services and tiny house communities.",
            "title": "Shire of Boddington Tiny Home Rules (2026)",
            "desc": "Shire of Boddington tiny house on wheels policy (LPP 21): development approval for all, 50 m² definition, single house or granny flat, allowed zones, parking, services, bushfire and tiny house communities.",
            "eyebrow": "Council guide", "h1": "Shire of Boddington tiny home rules", "crumb": "Boddington tiny homes",
            "answer": "<p>In the Shire of Boddington, a tiny house on wheels of up to <strong>50 m²</strong> can be lived in with <strong>development approval</strong> under Local Planning Policy 21. On its own lot it's treated as a house, and next to an existing house as a granny flat.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/wheels-vs-fixed-tiny-home", "Wheels vs fixed tiny home"), ("/rent-out-tiny-home-wa", "Renting out a tiny home in WA"), ("/tiny-home-stay-calculator", "Tiny home stay calculator")],
            "sources": [("Planning and local planning policies, Shire of Boddington", "https://www.boddington.wa.gov.au/develop/planning/planning.aspx"),
                        ("Draft Local Planning Policy 21 Tiny Houses on Wheels announcement, Shire of Boddington", "https://www.boddington.wa.gov.au/news/boddington-set-to-welcome-tiny-homes-draft-local-planning-policy-21-tiny-houses-on-wheels/12102")]}
