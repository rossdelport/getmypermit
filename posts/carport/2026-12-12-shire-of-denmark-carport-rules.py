BODY = """
<h2>Does a carport need a building permit in Denmark?</h2>
<p>The Shire of Denmark's August 2026 information sheet is clear:</p>
<ul>
<li>An <strong>attached</strong> carport always needs a building permit. There's no exemption.</li>
<li>A <strong>freestanding</strong> carport is only exempt if it's no more than <strong>10 m²</strong>, no more than 2.4 m high, and not in wind region C or D.</li>
</ul>
<p>Most carports that fit a car are bigger than 10 m², so expect to need a permit. Check with our <a href="/carport-size-without-approval">carport size without approval</a> guide. The Shire also warns: don't assume a structure is exempt just because it's small.</p>

<h2>Planning still applies</h2>
<p>Even without a building permit, a carport must meet planning rules for setbacks, zoning, heritage and bushfire. Check setbacks, easements and any site conditions before you finalise the design.</p>

<h2>Who can build it?</h2>
<table>
<tr><th>Value of carport work</th><th>Builder needed?</th></tr>
<tr><td>Under $50,000</td><td>A registered builder or owner-builder approval is generally not needed</td></tr>
<tr><td>$50,000 or more</td><td>Generally a registered builder or approved owner-builder</td></tr>
</table>
<p>A permit is still needed either way if the carport isn't exempt.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 (with a BA3 certificate from a building surveyor) or a BA2, where the Shire checks the design.</li>
<li>A cost estimate including GST, and planning approval or proof it isn't needed.</li>
<li>A site plan (about 1:200) with boundaries, setbacks, levels and a north point. See our <a href="/carport-site-plan">carport site plan guide</a>.</li>
<li>Elevations (about 1:100 on A3), floor plan and cross-section.</li>
<li>Structural details, wind and soil classification where needed, and stormwater.</li>
<li>If attached, details of how it connects to the house. Read <a href="/attached-vs-freestanding-carport">attached vs freestanding carports</a>.</li>
</ul>
<p>Work over $100,000 attracts a 0.2% CTF levy. Fees change, so check the Shire's current schedule. Call Development Services on (08) 9848 0300.</p>
"""

FAQS = [
    ("Does an attached carport need a permit in Denmark?",
     "Yes. The Shire says an attached carport has no building permit exemption."),
    ("How big can a freestanding carport be in Denmark without a permit?",
     "No more than 10 m² and 2.4 m high, and not in wind region C or D. Most carports are bigger."),
    ("Do I need a registered builder for a carport in Denmark?",
     "Generally only if the work is valued at $50,000 or more."),
    ("What scale should Denmark carport plans be?",
     "As a guide, the site plan at 1:200 and elevations at 1:100 on A3, professionally drawn."),
]


def page(S):
    return {"path": "shire-of-denmark-carport-rules.html", "published": "2026-12-12", "type": "Council guide", "icon": "pin",
            "card": "Shire of Denmark carport rules: attached carports always need a permit, the 10 m² exemption, builders and what to lodge.",
            "title": "Shire of Denmark Carport Rules (2026)",
            "desc": "Shire of Denmark carport rules: when a carport needs a building permit, the 10 m² freestanding exemption, planning, the $50,000 builder rule and what to lodge.",
            "eyebrow": "Council guide", "h1": "Shire of Denmark carport rules", "crumb": "Denmark carport rules",
            "answer": "<p>In the Shire of Denmark, an <strong>attached</strong> carport always needs a building permit. A freestanding one is only exempt if it's no more than <strong>10 m²</strong> and 2.4 m high, which is too small for most cars. Planning rules still apply.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/carport-site-plan", "Carport site plan"), ("/attached-vs-freestanding-carport", "Attached vs freestanding carports")],
            "sources": [("Building Information Sheet: Carport, Verandah/Patio & Pergola, Shire of Denmark", "https://www.denmark.wa.gov.au/documents/11819/building-information-sheet-carport-patio-pergola")]}
