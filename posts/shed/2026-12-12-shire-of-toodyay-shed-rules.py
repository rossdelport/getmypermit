BODY = """
<h2>When a shed doesn't need a building permit</h2>
<p>The Shire of Toodyay says a freestanding shed (a Class 10a building) doesn't need a building permit if it:</p>
<ul>
<li>Has a floor area of <strong>10 m²</strong> or less.</li>
<li>Is no more than <strong>2.4 m</strong> high.</li>
<li>Is not in wind region C or D.</li>
</ul>
<p>Most farm and hobby sheds are bigger, so they need a permit. Planning rules may also apply on rural land: see <a href="/rural-shed-approval">rural shed approval</a>. Check your size with our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Shed or garage?</h2>
<p>Toodyay calls a <strong>shed</strong> an enclosed, non-habitable building that stands apart from the house. A <strong>garage</strong> is enclosed, attached to the house and holds vehicles. Both are Class 10a, and neither can be lived in.</p>

<h2>What to lodge for a BA2</h2>
<ul>
<li>A completed BA2 form, from the Shire office or the Building Commission website.</li>
<li>A site plan at 1:200 showing all existing structures, floor and ground levels, and any retaining walls.</li>
<li>An elevation or section of the shed at 1:50.</li>
<li>A bushfire (BAL) assessment if the work is over $20,000 and the shed is within 6 m of the house.</li>
<li>An engineer's detail, signed in ink (no photocopies), if retaining walls will carry extra loads such as vehicles or buildings.</li>
</ul>
<p>Our <a href="/shed-permit-checklist">shed permit checklist</a> covers the rest.</p>

<h2>Fees</h2>
<table>
<tr><th>Item</th><th>Amount</th></tr>
<tr><td>BA2 application fee</td><td>0.32% of the construction value, minimum $121</td></tr>
<tr><td>Building Services Levy, under $45,000</td><td>$61.65</td></tr>
<tr><td>Building Services Levy, over $45,000</td><td>0.137% of the value</td></tr>
<tr><td>Construction Training Fund levy</td><td>0.2%, only if the value is over $100,000</td></tr>
</table>
<p>Contact the Shire before you build if you're unsure. Councils vary, and Toodyay's rules can change.</p>
"""

FAQS = [
    ("How big can a shed be in Toodyay without a permit?",
     "Up to 10 m² in floor area and no more than 2.4 m high, if it's freestanding and not in wind region C or D."),
    ("How much is a shed permit in the Shire of Toodyay?",
     "The BA2 fee is 0.32% of the construction value, with a $121 minimum, plus a $61.65 Building Services Levy for work under $45,000."),
    ("Does a Toodyay shed need a bushfire assessment?",
     "A BAL assessment is needed if the work is over $20,000 and the shed is within 6 m of the house."),
    ("What scale should my Toodyay shed plans be?",
     "The site plan at 1:200 and the elevation or section at 1:50."),
]


def page(S):
    return {"path": "shire-of-toodyay-shed-rules.html", "published": "2026-12-12", "type": "Council guide", "icon": "pin",
            "card": "Shire of Toodyay shed rules: the 10 m² and 2.4 m exemption, what to lodge for a BA2, bushfire rules and fees.",
            "title": "Shire of Toodyay Shed Rules (2026)",
            "desc": "Shire of Toodyay shed rules: when a shed needs a building permit, the 10 m² and 2.4 m exemption, BA2 checklist, bushfire assessment and the 0.32% fee.",
            "eyebrow": "Council guide", "h1": "Shire of Toodyay shed rules", "crumb": "Toodyay shed rules",
            "answer": "<p>In the Shire of Toodyay, a freestanding shed of <strong>10 m²</strong> or less and no more than <strong>2.4 m</strong> high needs no building permit. Bigger sheds need a BA2, with a fee of 0.32% of the value (minimum $121) plus the Building Services Levy.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("Sheds and outbuildings, Shire of Toodyay", "https://www.toodyay.wa.gov.au/plan-develop-build/building/sheds-and-outbuildings.aspx")]}
