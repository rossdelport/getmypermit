BODY = """
<h2>Do you need a building permit for a carport in Murray?</h2>
<p>Usually yes. Under the state rules the Shire of Murray follows, only a freestanding carport of <strong>10 m&sup2; or less</strong> and up to 2.4 m high skips the building permit. That's too small for most cars. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>
<p>One exception: the Shire says freestanding Class 10 buildings (including carports) that aren't attached to a house are exempt from a building permit on land zoned <strong>Rural</strong>. See <a href="/attached-vs-freestanding-carport">attached vs freestanding carports</a>.</p>

<h2>Planning approval</h2>
<ul>
<li><strong>Residential areas:</strong> a carport added to a house usually needs no development application if it meets the R-Codes and local rules. You need one in a flood prone or heritage area, or if you want to vary a standard.</li>
<li><strong>Rural Residential areas:</strong> the Shire's 2026 Exemptions policy lets carports, patios and pergolas next to a house skip planning approval if they meet the zone's standards, like sitting inside the building envelope.</li>
<li><strong>Canal lots, heritage places and bushfire-affected land</strong> fall outside that exemption policy.</li>
</ul>
<p>The Shire's Outbuildings policy treats garages and carports separately from sheds, so its shed size limits don't apply to a carport.</p>

<h2>Applying</h2>
<ul>
<li>BA2 (uncertified, 25 working days) or BA1 (certified, 10 working days).</li>
<li>A site plan showing setbacks, other buildings, septic and leach drains. See <a href="/carport-site-plan">carport site plans</a>.</li>
<li>Fees start at $121 plus a $61.65 Building Services Levy.</li>
<li>Lodge in person in Pinjarra, by post or by email to mailbag@murray.wa.gov.au.</li>
</ul>

<h2>When you finish</h2>
<p>A notice of completion must reach the Shire within 7 days of finishing.</p>
<p>Councils vary, so check your zoning before you build. Building Services: 9531 7605.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Murray?",
     "Usually yes. Only a freestanding carport of 10 m2 or less and up to 2.4 m high is exempt, plus freestanding ones on Rural zoned land."),
    ("Does a carport need planning approval in Murray?",
     "Usually not in residential areas if it meets the rules. On Rural Residential lots it can be exempt if it is in the building envelope."),
    ("How long does a carport permit take in Murray?",
     "Up to 25 working days uncertified or 10 working days certified."),
    ("What does a carport permit cost in Murray?",
     "The Shire fee starts at $121 plus a $61.65 levy, rising with the value of the work."),
]


def page(S):
    return {"path": "shire-of-murray-carport-rules.html", "published": "2026-12-23", "type": "Council guide", "icon": "pin",
            "card": "Shire of Murray carport rules: permits, rural zone exemption, planning exemptions and fees.",
            "title": "Shire of Murray Carport Rules (2026)",
            "desc": "Shire of Murray carport rules: when you need a building permit, the Rural zone exemption, planning exemptions for residential and rural residential lots, timeframes and fees.",
            "eyebrow": "Council guide", "h1": "Shire of Murray carport rules", "crumb": "Murray carports",
            "answer": "<p>In the Shire of Murray, most carports need a <strong>building permit</strong>. Exceptions are tiny freestanding ones (10 m&sup2; or less, up to 2.4 m) and freestanding ones on <strong>Rural</strong> zoned land. Planning approval is usually not needed if the carport meets the rules.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/attached-vs-freestanding-carport", "Attached vs freestanding carports"), ("/carport-site-plan", "Carport site plans")],
            "sources": [("Sheds, Garages and Workshops fact sheet, Shire of Murray", "https://www.murray.wa.gov.au/documents/178/sheds-garages-workshops-and-outbuildings"),
                        ("Local Planning Policy: Exemptions from Development Approval, Shire of Murray", "https://www.murray.wa.gov.au/documents/836/exemptions-from-development-approval-local-planning-policy"),
                        ("Development Applications, Shire of Murray", "https://www.murray.wa.gov.au/plan-and-build/planning-applications/development-applications.aspx")]}
