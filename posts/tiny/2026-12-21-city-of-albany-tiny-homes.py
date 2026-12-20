BODY = """
<h2>Living on your block while you build</h2>
<p>Many people want to live in a caravan or tiny home on wheels while their house goes up. The City of Albany says this may be considered in some cases, but it is <strong>not automatically allowed</strong>. Approval and other rules may apply.</p>

<h2>Albany's temporary accommodation policy</h2>
<p>The City's Local Planning Policy 2.2 covers living in a caravan while a permanent home is built. It says:</p>
<ul>
<li>You need a current <strong>building permit for the house</strong> before the City will consider it.</li>
<li>Only some lot sizes and zones qualify.</li>
<li>It is only for a set period of time.</li>
<li>There are rules on toilets, showers, laundry and wastewater, and on how the caravan is used.</li>
</ul>
<p>The City says this policy is <strong>under review</strong> after changes to state law, so use it as a guide only and call before you make plans.</p>

<h2>What the City looks at</h2>
<ul>
<li><strong>Your lot:</strong> size, zoning and services.</li>
<li><strong>Your new home:</strong> the caravan must be linked to building the house.</li>
<li><strong>Water and wastewater:</strong> a proper toilet, bathroom and laundry setup. A septic system may need its own City approval.</li>
<li><strong>The building site:</strong> living space kept safe next to the works.</li>
</ul>

<h2>Steps before you set up</h2>
<ol>
<li>Check your zoning, lot size and services.</li>
<li>Get the building permit for the house.</li>
<li>Plan how you'll handle toilet, shower, laundry, water and waste.</li>
<li>Contact the City and get any approvals before you move in.</li>
</ol>

<h2>The state rules</h2>
<p>Across WA, you can usually stay in a caravan on your own land for up to 5 nights in any 28 days. Longer stays, up to 24 months, need council approval. See <a href="/live-in-caravan-on-own-land-wa">living in a caravan on your own land</a> and <a href="/tiny-home-vs-caravan">tiny home vs caravan</a>.</p>
<p>A tiny home fixed to the ground is a house, not a caravan, and needs a building permit. See <a href="/tiny-home-vs-transportable">tiny home vs transportable</a>. Councils vary, so check your lot first.</p>
"""

FAQS = [
    ("Can I live in a caravan while I build in Albany?",
     "Maybe. The City may consider it, but it isn't automatic. You need a building permit for the house first."),
    ("How long can I live in a caravan on my land in Albany?",
     "The City's policy limits it to a set period, and the policy is under review. Check with the City for the current limit."),
    ("Do I need a toilet and shower for a caravan in Albany?",
     "Yes. Proper toilet, bathroom, laundry and wastewater arrangements are needed."),
    ("Is a fixed tiny home treated like a caravan in Albany?",
     "No. A tiny home fixed to the ground is a building and needs a building permit."),
]


def page(S):
    return {"path": "city-of-albany-tiny-homes.html", "published": "2026-12-21", "type": "Council guide", "icon": "pin",
            "card": "City of Albany tiny home rules: living in a caravan while you build, policy 2.2, facilities and steps.",
            "title": "City of Albany Tiny Home Rules (2026)",
            "desc": "City of Albany rules for living in a caravan or tiny home on wheels while you build: Local Planning Policy 2.2, building permit first, facilities, wastewater and state limits.",
            "eyebrow": "Council guide", "h1": "City of Albany tiny home rules", "crumb": "Albany tiny homes",
            "answer": "<p>The City of Albany may let you live in a caravan or tiny home on wheels while you build, but it isn't automatic. You need a <strong>building permit for the house</strong> first, proper toilet and wastewater setup, and City approval. Its policy is under review, so call first.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/live-in-caravan-on-own-land-wa", "Living in a caravan on your own land"), ("/tiny-home-vs-caravan", "Tiny home vs caravan"), ("/tiny-home-vs-transportable", "Tiny home vs transportable")],
            "sources": [("Temporary Accommodation While Building, City of Albany", "https://www.albany.wa.gov.au/develop-build-do-business/building-structures/houses-dwellings/temporary-accommodation-while-building.aspx"),
                        ("Local Planning Policy 2.2 Temporary Accommodation, City of Albany", "https://www.albany.wa.gov.au/documents/15483/local-planning-policy-22-temporary-accommodation"),
                        ("Temporary accommodation and camping outside of caravan parks, WA Government", "https://www.wa.gov.au/government/publications/temporary-accommodation-and-camping-outside-of-caravan-parks")]}
