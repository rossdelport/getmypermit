BODY = """
<h2>How York treats a tiny home on wheels</h2>
<p>The Shire of York counts a tiny home on wheels (THOW) as <strong>temporary accommodation</strong>, the same as a caravan or RV used for sleeping on private land. Its Policy H3, last reviewed in February 2026, sets the rules.</p>
<p>York defines a THOW as a home on a wheeled base, no bigger than <strong>50 m²</strong>, built with house-grade materials and able to be licensed as a vehicle. Converted buses, trucks, park homes and sea containers don't count.</p>

<h2>The key limits</h2>
<table>
<tr><th>Situation</th><th>Rule</th></tr>
<tr><td>Short stay</td><td>Up to 5 nights in any 28 days with no approval</td></tr>
<tr><td>Longer stay</td><td>Apply to the Shire, approval for up to 24 months</td></tr>
<tr><td>Second approval on the same lot</td><td>Up to 3 months; longer needs the Minister</td></tr>
<tr><td>Heritage areas, heritage-listed places, Avon River floodplain</td><td>Not allowed unless Council approves</td></tr>
</table>
<p>Applications are only considered in the Residential, Rural Residential, Rural Smallholdings, Rural Townsite and Rural zones. If there's already a house on the lot, the tiny home must sit <strong>behind</strong> it. Use our <a href="/tiny-home-stay-calculator">tiny home stay calculator</a> to work out your nights.</p>

<h2>What the Shire checks</h2>
<ul>
<li>You own the land or have a legal right to live there.</li>
<li>Power, drinking water, wastewater, cooking and laundry facilities.</li>
<li>Smoke detection and fire safety, plus rubbish collection.</li>
<li>A Bushfire Management Plan if the land is bushfire prone.</li>
<li>R-Code or scheme setbacks, and the home fully inside your boundaries.</li>
</ul>
<p>The Shire writes to your neighbours, and Environmental Health inspects the site before approving.</p>

<h2>Renewing after 24 months</h2>
<p>A renewal is a fresh application. You'll need a structural report on the tiny home and proof of a valid building permit for a permanent house, with real progress on the build. So in York, a tiny home is a step toward a house, not a long-term home on its own. It can't be used for holiday rental either. See <a href="/renew-tiny-home-approval">renewing a tiny home approval</a> and <a href="/tiny-home-vs-caravan">tiny home vs caravan</a>.</p>
"""

FAQS = [
    ("Can I live in a tiny home in the Shire of York?",
     "Yes, with approval as temporary accommodation for up to 24 months. Stays of up to 5 nights in 28 days need no approval."),
    ("Can I renew a tiny home approval in York?",
     "Yes, but a renewal needs a structural report and proof of a valid building permit for a permanent house, with the build progressing."),
    ("Where can't I put a tiny home in York?",
     "Not in heritage areas, on heritage-listed places or in the Avon River floodplain unless Council approves it."),
    ("Can I rent my York tiny home to holiday makers?",
     "No. Policy H3 says temporary accommodation must not be used for holiday rental or tourism."),
]


def page(S):
    return {"path": "shire-of-york-tiny-homes.html", "published": "2026-12-10", "type": "Council guide", "icon": "pin",
            "card": "Shire of York tiny home rules: 5 nights free, approvals up to 24 months, the 50 m² definition and renewal conditions.",
            "title": "Shire of York Tiny Home Rules (2026)",
            "desc": "Shire of York tiny home rules under Policy H3: 5 nights without approval, temporary approvals up to 24 months, the 50 m² tiny home definition, zones, heritage limits and renewals.",
            "eyebrow": "Council guide", "h1": "Shire of York tiny home rules", "crumb": "York tiny home rules",
            "answer": "<p>In the Shire of York, you can stay in a tiny home on wheels for up to <strong>5 nights in any 28 days</strong> without approval. Longer needs a temporary accommodation approval for up to <strong>24 months</strong>, and renewals need a building permit for a permanent house.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/renew-tiny-home-approval", "Renew a tiny home approval"), ("/tiny-home-vs-caravan", "Tiny home vs caravan")],
            "sources": [("Policy H3 Temporary Accommodation, Shire of York", "https://www.york.wa.gov.au/Profiles/york/Assets/ClientData/Policy_H3_-_Temporary_Accommodation.pdf")]}
