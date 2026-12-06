BODY = """
<h2>Carports always need a permit</h2>
<p>The City of Kalamunda's Information Sheet 1 lists carports and garages as work that needs a building permit. Unlike patios and sheds, it doesn't mention any exemptions for carports. You can only start once the permit is issued.</p>

<h2>Planning approval may also apply</h2>
<p>The City says building work may also need development approval from Planning, and it's your job to get that first and make sure the building plans match it. A carport in the front setback or on a boundary is the usual trigger. Councils vary, so check with the City's duty planner (bookable online). See <a href="/front-setback-carport-calculator">front setback carport calculator</a> and <a href="/carport-on-boundary">carport on the boundary</a>.</p>

<h2>Which form to use</h2>
<table>
<tr><th>Application</th><th>What it means</th><th>City's time limit</th></tr>
<tr><td>Certified (BA1)</td><td>You get a Certificate of Design Compliance from a registered building surveyor first.</td><td>10 business days</td></tr>
<tr><td>Uncertified (BA2)</td><td>The City checks and certifies it. Only for houses and Class 10 structures like carports.</td><td>25 business days</td></tr>
</table>
<p>All applications must be lodged online.</p>

<h2>What to send</h2>
<ul>
<li>Site plan at 1:200 or better: boundaries, easements, setbacks, existing buildings, crossover, stormwater, north point and street name.</li>
<li>Elevations and a cross section at 1:50 or 1:100: roof pitch, eave height, ground levels, footings and roof structure.</li>
<li>Engineer's details where needed.</li>
<li>Any development approval, with its conditions dealt with first.</li>
</ul>
<p>The City has a "typical layouts for outbuildings, patios and front fences" drawing showing the level of detail it expects. More in <a href="/carport-site-plan">carport site plan</a>.</p>

<h2>Bushfire prone lots</h2>
<p>Much of Kalamunda is bushfire prone. The City's checklist says detached Class 10a roof structures are exempt from the BAL assessment step, so a freestanding carport usually won't need one. An attached carport may need to meet the house's BAL rating.</p>

<h2>Enclosing a carport</h2>
<p>Turning a carport into a room is a conversion to a habitable room. It needs its own permit, and the City's Information Sheet 3 explains what's required. See <a href="/enclose-a-carport">enclosing a carport</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Kalamunda?",
     "Yes. The City lists carports as needing a building permit, with no exemptions mentioned."),
    ("How long does a carport permit take in Kalamunda?",
     "Up to 10 business days for a certified BA1, or 25 business days for an uncertified BA2."),
    ("Does a carport need a BAL assessment in Kalamunda?",
     "A detached carport is usually exempt from the BAL step. An attached one may need to meet the house's rating."),
    ("Can I lodge a carport application in person in Kalamunda?",
     "No. The City says all applications must be lodged online."),
]


def page(S):
    return {"path": "city-of-kalamunda-carport-rules.html", "published": "2026-12-07", "type": "Council guide", "icon": "pin",
            "card": "City of Kalamunda carport rules: permit always needed, BA1 vs BA2 timeframes, plans checklist and bushfire areas.",
            "title": "City of Kalamunda Carport Rules (2026)",
            "desc": "City of Kalamunda carport rules: building permit requirements, planning approval, BA1 vs BA2 timeframes, the plans checklist, bushfire prone lots and enclosing a carport.",
            "eyebrow": "Council guide", "h1": "City of Kalamunda carport rules", "crumb": "Kalamunda carport rules",
            "answer": "<p>In the City of Kalamunda, every carport needs a building permit, lodged online. A certified BA1 is decided within <strong>10 business days</strong> and an uncertified BA2 within <strong>25</strong>. Some carports also need planning approval first.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-site-plan", "Carport site plan"), ("/enclose-a-carport", "Enclosing a carport")],
            "sources": [("Building Information Sheet 1: Do I need a building permit?, City of Kalamunda", "https://www.kalamunda.wa.gov.au/docs/default-source/building/information-sheets/1bldinfosheet-faq.pdf"),
                        ("Building Information Sheet 2: Building application checklist, City of Kalamunda", "https://www.kalamunda.wa.gov.au/docs/default-source/building/information-sheets/2bldinfosheet.pdf"),
                        ("Building Information Sheets, City of Kalamunda", "https://www.kalamunda.wa.gov.au/building-development/building/information-sheets")]}
