BODY = """
<h2>Does a carport need a building permit in Boddington?</h2>
<p>Usually yes. The Shire of Boddington's carport sheet says:</p>
<ul>
<li>Any carport <strong>attached</strong> to another structure needs a building permit, whatever its size or height.</li>
<li>Only a freestanding structure of <strong>10 m²</strong> or less and no more than <strong>2.4 m</strong> high is exempt. That's too small for most cars.</li>
</ul>
<p>The Shire defines a carport as a roofed shelter for one or more vehicles that is unenclosed and has no door. Add a door and it's a garage. See <a href="/attached-vs-freestanding-carport">attached vs freestanding carports</a>.</p>

<h2>Setbacks in residential zones</h2>
<table>
<tr><th>Situation</th><th>Usual setback</th></tr>
<tr><td>Carport under 9 m long</td><td>Nil to a side boundary, 1 m to the rear</td></tr>
<tr><td>Carport over 9 m long</td><td>1.5 m to a side or rear boundary</td></tr>
<tr><td>On a secondary street boundary</td><td>1.5 m, whatever the length</td></tr>
<tr><td>At right angles to the street</td><td>At least 3 m from the front</td></tr>
</table>
<p>Carports, attached or not, count in the 6 m average front setback. Planning approval may be needed, so check with the Shire's planning team first. More in <a href="/carport-on-boundary">carports on the boundary</a>.</p>

<h2>What to lodge</h2>
<p>For an uncertified BA2, the Shire's checklist asks for:</p>
<ul>
<li>A site plan at 1:200 with levels, boundary setbacks, any septic system and a north point.</li>
<li>Floor plan and elevations at 1:100, with ridge height and roof pitch.</li>
<li>Cross sections, specifications and structural engineer's details.</li>
<li>Registered builder or owner-builder details if the work is $20,000 or more.</li>
</ul>
<p>A certified BA1 needs a BA3 Certificate of Design Compliance from a private building surveyor instead. Our <a href="/carport-site-plan">carport site plan guide</a> shows what to draw.</p>

<h2>Timeframes</h2>
<p>The Shire has up to 25 business days for a BA2 and 10 for a BA1. If it asks for more information, you get up to 21 calendar days to supply it, or the application may be refused. A permit is generally valid for 2 years, with a possible 6-month extension. The builder lodges a BA7 notice within 7 days of finishing. Contact the Shire on 08 9883 4999.</p>
"""

FAQS = [
    ("Does an attached carport need a permit in Boddington?",
     "Yes. The Shire says every carport attached to another structure needs a building permit, regardless of size or height."),
    ("How close to the boundary can a carport be in Boddington?",
     "In residential zones, a carport under 9 m long can usually be built to a side boundary, with 1 m to the rear. Longer ones need 1.5 m."),
    ("How long does a carport permit take in Boddington?",
     "Up to 25 business days for an uncertified BA2, or 10 for a certified BA1."),
    ("How long is a Boddington building permit valid?",
     "Generally 2 years, and you can apply for an extension of up to 6 months."),
]


def page(S):
    return {"path": "shire-of-boddington-carport-rules.html", "published": "2026-12-11", "type": "Council guide", "icon": "pin",
            "card": "Shire of Boddington carport rules: attached carports always need a permit, setbacks, what to lodge and timeframes.",
            "title": "Shire of Boddington Carport Rules (2026)",
            "desc": "Shire of Boddington carport rules: when a carport needs a building permit, residential setbacks, the BA2 checklist, BA1 vs BA2 timeframes and permit validity.",
            "eyebrow": "Council guide", "h1": "Shire of Boddington carport rules", "crumb": "Boddington carport rules",
            "answer": "<p>In the Shire of Boddington, every <strong>attached</strong> carport needs a building permit, whatever its size. Only a freestanding structure of 10 m² or less and up to 2.4 m high is exempt. In residential zones, a carport under 9 m long can usually go to a side boundary.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/attached-vs-freestanding-carport", "Attached vs freestanding carports"), ("/carport-on-boundary", "Carports on the boundary"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Information Sheet and Checklist: Carports, Shire of Boddington", "https://www.boddington.wa.gov.au/documents/22690/information-sheet-and-checklist-carports")]}
