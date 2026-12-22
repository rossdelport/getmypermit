BODY = """
<h2>Do you need a building permit for a shed in Murray?</h2>
<p>The Shire of Murray says any shed, garage or workshop over <strong>10 m&sup2;</strong> and more than 2.4 m high needs a building permit. One exception: a freestanding shed on land zoned <strong>Rural</strong> is exempt from a building permit under state rules. Check yours with the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Size limits without planning approval</h2>
<p>Murray's Domestic Outbuildings policy (updated June 2026) sets the total shed area and height allowed by lot size. Stay inside these and you usually don't need planning approval:</p>
<ul>
<li><strong>Up to 600 m&sup2;:</strong> 10% of the lot, walls 2.7 m, ridge 4.2 m.</li>
<li><strong>601 to 1,000 m&sup2;:</strong> 75 m&sup2;, walls 3.0 m, ridge 4.2 m.</li>
<li><strong>1,001 to 2,000 m&sup2;:</strong> 100 m&sup2;, walls 3.0 m, ridge 4.2 m.</li>
<li><strong>2,001 to 5,000 m&sup2;:</strong> 125 m&sup2;, walls 3.0 m, ridge 4.2 m.</li>
<li><strong>5,001 to 10,000 m&sup2;:</strong> 150 m&sup2;, walls 3.0 m, ridge 4.2 m.</li>
<li><strong>1 to 4 ha:</strong> 240 m&sup2;, walls 4.2 m, ridge 5.2 m.</li>
<li><strong>Over 4 ha:</strong> 300 m&sup2;, walls 4.2 m, ridge 5.2 m.</li>
</ul>
<p>Sheds on canal-zoned lots always need planning approval first.</p>

<h2>Where it can go</h2>
<ul>
<li>Not closer to the street than the house, and not in the street setback area.</li>
<li>Residential lots: at least <strong>0.5 m</strong> from side and rear boundaries. Taller walls need bigger setbacks.</li>
<li>Rural residential lots: inside the building envelope, or about 20 m from boundaries on most special rural lots.</li>
<li>At least 1.8 m from leach drains and 1.2 m from septic tanks.</li>
</ul>

<h2>House first?</h2>
<p>On residential land, the house must already be there or be built at the same time. On rural residential lots, a shed can go up first, but only to store equipment for looking after the land. See <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Use, fees and builders</h2>
<p>Sheds can't be lived in or used for business. Fees start at $121 plus a $61.65 levy. Sheds over $50,000 must be built by a registered builder. Spans over 6 m need an engineer's sign-off. See the <a href="/shed-permit-checklist">shed permit checklist</a>. Councils vary, so check your zoning.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Murray?",
     "Yes if it is over 10 m2 and over 2.4 m high. Freestanding sheds on Rural zoned land are exempt from a building permit."),
    ("How big can a shed be in Murray without planning approval?",
     "It depends on lot size: 75 m2 on 601 to 1,000 m2 lots, up to 300 m2 on lots over 4 ha."),
    ("How close to the boundary can a shed be in Murray?",
     "Usually 0.5 m from side and rear boundaries on residential lots, if it meets the size limits."),
    ("Can I build a shed before my house in Murray?",
     "Only on rural residential lots, and only for storing equipment used to look after the land."),
]


def page(S):
    return {"path": "shire-of-murray-shed-rules.html", "published": "2026-12-23", "type": "Council guide", "icon": "pin",
            "card": "Shire of Murray shed rules: size by lot area, heights, setbacks, rural exemption and fees.",
            "title": "Shire of Murray Shed Rules (2026)",
            "desc": "Shire of Murray shed rules: when a building permit is needed, size and height limits by lot area under the Domestic Outbuildings policy, setbacks, rural lots and fees.",
            "eyebrow": "Council guide", "h1": "Shire of Murray shed rules", "crumb": "Murray sheds",
            "answer": "<p>In the Shire of Murray, a shed over <strong>10 m&sup2;</strong> and 2.4 m high needs a building permit, except freestanding sheds on Rural land. Size limits go by lot area, from <strong>75 m&sup2;</strong> on a 601 to 1,000 m&sup2; lot up to <strong>300 m&sup2;</strong> over 4 ha.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("Local Planning Policy: Domestic Outbuildings, Shire of Murray", "https://www.murray.wa.gov.au/documents/833/domestic-outbuilding-local-planning-policy"),
                        ("Sheds, Garages and Workshops fact sheet, Shire of Murray", "https://www.murray.wa.gov.au/documents/178/sheds-garages-workshops-and-outbuildings")]}
