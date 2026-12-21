BODY = """
<h2>When you don't need planning approval</h2>
<p>The Shire of Capel says a granny flat (ancillary dwelling) on a <strong>Residential</strong> lot doesn't need development approval if it meets the R-Codes. The Shire's sheet lists:</p>
<ul>
<li>A floor area of up to <strong>70 m&sup2;</strong>.</li>
<li>Parking: 2 bays for the house plus 1 for the granny flat.</li>
<li>It sits behind the street setback line.</li>
<li>It matches the house in colour, roof pitch and materials.</li>
<li>The house still keeps its required open space and outdoor living area.</li>
</ul>
<p>The Shire's 2023 sheet also lists a 350 m&sup2; minimum lot size. The state removed that limit in 2024, so ask the Shire which applies. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a> and <a href="/granny-flat-parking">granny flat parking</a>.</p>

<h2>Rural and other zones</h2>
<p>On <strong>Rural, Rural Residential, Priority Agriculture</strong> and <strong>Mixed Use Residential</strong> land, you always need development approval. In other zones, granny flats aren't allowed at all. The Shire's Local Planning Policy 6.10 has the details.</p>

<h2>Bushfire areas</h2>
<p>In a bushfire prone area, you'll need a Bushfire Attack Level (BAL) assessment from an accredited practitioner with your application.</p>

<h2>Sheds, transportables and sea containers</h2>
<ul>
<li>Turning a shed into a granny flat means meeting every current building rule, including energy, bushfire and structural ones.</li>
<li>Second-hand homes may be allowed if they fit the policy.</li>
<li>Sea containers and dongas are <strong>not allowed</strong> to be lived in.</li>
</ul>

<h2>Septic systems</h2>
<p>If the house and granny flat together have <strong>6 or more bedrooms</strong>, you'll need a separate septic system or a bigger one. This must be approved before the building permit.</p>

<h2>Building permit</h2>
<p>A building permit is always needed. The Shire takes up to 25 business days for uncertified (BA2) and 10 for certified (BA1). Building plans also go to the Water Corporation. Need help? Call the Duty Planner on 9727 0222. Councils vary, so check your lot. See <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</p>
"""

FAQS = [
    ("Do I need planning approval for a granny flat in Capel?",
     "Not on a Residential lot if it meets the R-Codes. Rural, Rural Residential, Priority Agriculture and Mixed Use Residential lots always need it."),
    ("How big can a granny flat be in Capel?",
     "Up to 70 m2 floor area to skip planning approval on Residential land."),
    ("Can I use a sea container as a granny flat in Capel?",
     "No. The Shire doesn't allow sea containers or dongas to be lived in."),
    ("Do I need a bigger septic for a granny flat in Capel?",
     "Yes if the house and granny flat together have 6 or more bedrooms."),
]


def page(S):
    return {"path": "shire-of-capel-granny-flat-rules.html", "published": "2026-12-22", "type": "Council guide", "icon": "pin",
            "card": "Shire of Capel granny flat rules: 70 m2, parking, rural zones, sea containers and septic.",
            "title": "Shire of Capel Granny Flat Rules (2026)",
            "desc": "Shire of Capel granny flat rules: when no planning approval is needed, 70 m2 and parking, rural zones, bushfire areas, sea containers, septic and building permits.",
            "eyebrow": "Council guide", "h1": "Shire of Capel granny flat rules", "crumb": "Capel granny flats",
            "answer": "<p>In the Shire of Capel, a granny flat of up to <strong>70 m&sup2;</strong> on a Residential lot usually needs no planning approval if it meets the R-Codes. Rural and Rural Residential lots always need approval. A <strong>building permit</strong> is always required.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks")],
            "sources": [("Ancillary Dwellings Planning Information Sheet, Shire of Capel", "https://www.capel.wa.gov.au/Profiles/capel/Assets/ClientData/Document-Centre/Planning/Ancillary_Dwellings_.pdf"),
                        ("Ancillary Dwelling Building Information Sheet, Shire of Capel", "https://www.capel.wa.gov.au/Profiles/capel/Assets/ClientData/Document-Centre/Building_Services_Information_Sheets/Ancillary_Dwellings_-_Information_Sheet.pdf")]}
