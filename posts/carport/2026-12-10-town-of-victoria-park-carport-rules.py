BODY = """
<h2>When a carport doesn't need a building permit</h2>
<p>The Town of Victoria Park's "Do I need a building permit?" sheet says a carport, garage or shed is exempt only if it is <strong>all</strong> of these:</p>
<ul>
<li>Freestanding, not attached to the house or another building.</li>
<li><strong>10 m²</strong> or less in floor area.</li>
<li>No more than <strong>2.4 m</strong> high if within 1 m of a boundary, or 3 m high if 1 m or more from the boundary.</li>
<li>Not built of masonry.</li>
<li>Not closer to the street than the front of the house.</li>
</ul>
<p>Most real carports fit a car, so they're over 10 m² and need a permit. Check yours with our <a href="/carport-size-without-approval">carport size without approval</a> guide.</p>

<h2>When you do need a permit</h2>
<table>
<tr><th>Carport type</th><th>Permit needed?</th></tr>
<tr><td>Attached to the house</td><td>Yes</td></tr>
<tr><td>Over 10 m²</td><td>Yes</td></tr>
<tr><td>Too high for its distance from the boundary</td><td>Yes</td></tr>
<tr><td>Masonry or asbestos</td><td>Yes</td></tr>
<tr><td>On vacant land</td><td>Yes</td></tr>
<tr><td>In front of the house's front line</td><td>Yes</td></tr>
</table>
<p>Building over a service easement may need consent from the water or power authority. A carport in the front setback often needs planning approval too, so check with planning first. Try our <a href="/front-setback-carport-calculator">front setback carport calculator</a>.</p>

<h2>Timeframes and lodging</h2>
<p>The Town has 10 business days to decide a certified BA1 and 25 for an uncertified BA2. If your application is incomplete, the clock can stop while you supply the missing details, or it may be rejected. Applications are lodged through the Town's online e-Services portal. Home indemnity insurance is needed for residential work over $20,000, and a BA7 notice of completion is due within 7 days of finishing. Not sure which design to pick? Read <a href="/attached-vs-freestanding-carport">attached vs freestanding carports</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Victoria Park?",
     "Usually yes. Only freestanding, non-masonry carports of 10 m² or less, within the height limits and behind the front of the house, are exempt."),
    ("Does an attached carport need a permit in Victoria Park?",
     "Yes. The Town's sheet says any carport attached to another building needs a building permit."),
    ("How high can an exempt carport be in Victoria Park?",
     "No more than 2.4 m if within 1 m of a boundary, or 3 m if it's 1 m or more from the boundary."),
    ("How long does a carport permit take in Victoria Park?",
     "The Town has 10 business days for a certified BA1 and 25 for an uncertified BA2, once the application is complete."),
]


def page(S):
    return {"path": "town-of-victoria-park-carport-rules.html", "published": "2026-12-10", "type": "Council guide", "icon": "pin",
            "card": "Town of Victoria Park carport rules: the 10 m² exemption, height by boundary distance, front setback and how to apply.",
            "title": "Town of Victoria Park Carport Rules (2026)",
            "desc": "Town of Victoria Park carport rules: when a carport needs a building permit, the 10 m² limit, 2.4 m or 3 m height by boundary distance, attached carports, timeframes and lodging.",
            "eyebrow": "Council guide", "h1": "Town of Victoria Park carport rules", "crumb": "Victoria Park carport rules",
            "answer": "<p>In the Town of Victoria Park, a carport only skips a building permit if it's freestanding, <strong>10 m²</strong> or less, not masonry, behind the front of the house, and no higher than 2.4 m near a boundary (3 m further away). Attached or bigger carports need a permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback carport calculator"), ("/attached-vs-freestanding-carport", "Attached vs freestanding carports")],
            "sources": [("Do I need a Building Permit? (PDF), Town of Victoria Park", "https://www.victoriapark.wa.gov.au/Profiles/vicpark/Assets/ClientData/Documents/Develop_and_Build/Building/Building_information_and_FAQs/Do-I-need-a-Building-Permit.pdf"),
                        ("Building information and FAQs, Town of Victoria Park", "https://www.victoriapark.wa.gov.au/develop-and-build/building/building-information-and-faqs.aspx")]}
