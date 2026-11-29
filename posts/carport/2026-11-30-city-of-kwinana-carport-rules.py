
BODY = """
<h2>Building permit</h2>
<p>A carport in the City of Kwinana needs a building permit, like most carports in WA. Lodge a BA1 (certified by a private building surveyor) or a BA2 (checked by the City).</p>

<h2>Kwinana's carport policy</h2>
<p>The City's Local Planning Policy 14 (last reviewed December 2024) changes some R-Codes rules in the Residential zone. If your carport meets these rules, it usually doesn't need planning approval. The policy doesn't apply in the Special Residential zone.</p>

<h2>Carports on the side or rear boundary</h2>
<p>Under the normal R-Codes, carport posts can go on the boundary only if the carport is no more than 10 m long and 2.7 m high. Kwinana changes this. A carport can sit on the boundary (nil setback) if it:</p>
<ul>
<li>is no more than <strong>3 m</strong> high,</li>
<li>is behind the primary street setback, and</li>
<li>has its eaves, gutters and roof at least <strong>450 mm</strong> from the boundary.</li>
</ul>
<p>There's <strong>no 10 m length limit</strong> in Kwinana's version. More on this in <a href="/carport-on-boundary">carports on the boundary</a>.</p>

<h2>Corner blocks</h2>
<p>On a corner block, a carport can have its posts on the secondary street boundary if it's no more than <strong>3 m</strong> high, behind the primary street setback, and has its roof, eaves and gutters at least <strong>450 mm</strong> back. This only works if you drive in from the primary street. If the carport is reached from the secondary street, the normal setbacks apply. See <a href="/carport-corner-block">carports on corner blocks</a>.</p>

<h2>Height</h2>
<p>Both relaxed rules allow carports up to 3 m high. Above that, or if you can't meet the rules, you'll usually need planning approval. See <a href="/carport-height-wa">carport height in WA</a>.</p>

<h2>Next step</h2>
<p>If your carport doesn't meet the policy, the City assesses it against the R-Codes design principles through a planning application before the building permit.</p>
"""

FAQS = [
    ("Can a carport be on the boundary in Kwinana?",
     "Yes, under the City's policy, if it's no more than 3 m high, behind the primary street setback, and its roof, eaves and gutters are at least 450 mm from the boundary."),
    ("Is there a length limit for boundary carports in Kwinana?",
     "Kwinana's policy drops the usual R-Codes 10 m length limit. The 3 m height and 450 mm roof gap still apply."),
    ("Can I build a carport on the side street of a corner block in Kwinana?",
     "Yes, with posts on the boundary, if you drive in from the primary street, it's up to 3 m high and the roof is 450 mm back."),
    ("Do I need a building permit for a carport in Kwinana?",
     "Yes. Carports generally need a building permit."),
]


def page(S):
    return {"path": "city-of-kwinana-carport-rules.html", "published": "2026-11-30", "type": "Council guide", "icon": "pin",
            "card": "City of Kwinana carport rules: boundary carports up to 3 m high with no 10 m length limit, corner blocks and the 450 mm roof gap.",
            "title": "City of Kwinana Carport Rules (2026)",
            "desc": "City of Kwinana carport rules under Local Planning Policy 14: carports on side and rear boundaries up to 3 m high, no 10 m length limit, corner block secondary street setbacks and the 450 mm roof gap.",
            "eyebrow": "Council guide", "h1": "City of Kwinana carport rules", "crumb": "Kwinana carport rules",
            "answer": "<p>In the City of Kwinana, a carport can sit on a side or rear boundary if it's no more than <strong>3 m</strong> high, behind the street setback, and its roof is at least <strong>450 mm</strong> from the boundary. Kwinana drops the usual <strong>10 m</strong> length limit. You still need a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-on-boundary", "Carport on the boundary"), ("/carport-corner-block", "Carports on corner blocks"), ("/carport-height-wa", "Carport height in WA")],
            "sources": [("Local Planning Policy No. 14: Modified R-Codes deemed-to-comply provisions (reviewed 11 Dec 2024), City of Kwinana", "https://www.kwinana.wa.gov.au/council/documents,-publications-and-forms/publications-and-forms-(all)/policies/2012/policy-residential-development")]}
