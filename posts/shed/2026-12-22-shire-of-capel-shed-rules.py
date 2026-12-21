BODY = """
<h2>Do you need a building permit for a shed in Capel?</h2>
<p>Yes, unless the shed is freestanding, <strong>10 m&sup2; or less</strong> and no more than <strong>2.4 m</strong> high. That applies to sheds and garages alike. Check yours with the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>When you don't need planning approval</h2>
<p>The Shire of Capel's Outbuildings sheet lists the sizes you can build without development approval on residential land:</p>
<ul>
<li><strong>R30 and above:</strong> up to 60 m&sup2;, walls up to 2.4 m, ridge up to 4.2 m.</li>
<li><strong>R12.5 to R20:</strong> up to 80 m&sup2;, walls up to 2.7 m, ridge up to 4.2 m.</li>
<li><strong>R2.5 and R5:</strong> up to 120 m&sup2;, walls up to 3.5 m, ridge up to 4.2 m. It must sit inside a building envelope.</li>
</ul>
<p>On residential lots, setbacks follow the R-Codes, and all stormwater, including roof run-off, must stay on your lot.</p>

<h2>Rural residential and farm lots</h2>
<ul>
<li><strong>Rural Residential:</strong> up to 200 m&sup2; in total, walls up to 5 m, non-reflective cladding, inside the building envelope. A house permit must already be issued and the house well under way.</li>
<li><strong>Priority Agriculture:</strong> up to 300 m&sup2; on lots under 3 ha, or 400 m&sup2; on bigger lots. On lots under 15 ha, the house permit must be issued and building well under way. Reflective materials aren't allowed.</li>
</ul>
<p>See <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Timeframes</h2>
<p>An uncertified (BA2) application takes up to 25 business days. A certified (BA1) one takes up to 10. You get 21 days to send any extra information asked for. Permits last 2 years.</p>

<h2>Can I live in a shed?</h2>
<p>No. An outbuilding is not to be lived in. Turning a shed into a home means meeting all the current building rules, including energy, bushfire and structural standards.</p>
<p>Still unsure? The Shire's Duty Planner can be booked on 9727 0222. Councils vary, so check your zoning. See the <a href="/shed-permit-checklist">shed permit checklist</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Capel?",
     "Yes, unless it is freestanding, 10 m2 or less and no more than 2.4 m high."),
    ("How big can a shed be in Capel without planning approval?",
     "Usually 60 m2 at R30+, 80 m2 at R12.5 to R20, 120 m2 at R2.5 and R5, and 200 m2 on Rural Residential lots."),
    ("Can I build a shed before my house in Capel?",
     "On Rural Residential lots, usually only once the house permit is issued and building is well under way."),
    ("Can I use reflective cladding on a shed in Capel?",
     "Not on Priority Agriculture land. On Rural Residential lots, the exemption only applies to non-reflective cladding."),
]


def page(S):
    return {"path": "shire-of-capel-shed-rules.html", "published": "2026-12-22", "type": "Council guide", "icon": "pin",
            "card": "Shire of Capel shed rules: permit-free sizes, planning limits by zone, rural lots and timeframes.",
            "title": "Shire of Capel Shed Rules (2026)",
            "desc": "Shire of Capel shed rules: when a building permit is needed, sizes and heights allowed without planning approval by zone, rural residential and farm lots, and timeframes.",
            "eyebrow": "Council guide", "h1": "Shire of Capel shed rules", "crumb": "Capel sheds",
            "answer": "<p>In the Shire of Capel, any shed over <strong>10 m&sup2;</strong> or 2.4 m high needs a building permit. Without planning approval you can usually build up to <strong>60 m&sup2;</strong> (R30+), <strong>80 m&sup2;</strong> (R12.5 to R20), <strong>120 m&sup2;</strong> (R2.5 and R5) or <strong>200 m&sup2;</strong> on Rural Residential lots.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("Outbuildings Planning Information Sheet (June 2025), Shire of Capel", "https://www.capel.wa.gov.au/Profiles/capel/Assets/ClientData/Document-Centre/Building_Services_Information_Sheets/Outbuildings.pdf"),
                        ("Buildings and Structures: Sheds and Garages, Shire of Capel", "https://www.capel.wa.gov.au/plan-build/building-services/buildings-structures.aspx")]}
