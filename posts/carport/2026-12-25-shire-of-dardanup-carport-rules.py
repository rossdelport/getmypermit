BODY = """
<h2>Do you need a building permit for a carport?</h2>
<p>Yes. The Shire of Dardanup treats a carport as a Class 10a building. Only a freestanding structure of 10 m&sup2; or less and no more than 2.4 m high is exempt, and that's too small for a car. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Skipping planning approval</h2>
<p>The Shire's Exempted Development policy (CP091, updated October 2026) lets a carport in the <strong>Residential zone</strong> go ahead without planning approval if all of these are met:</p>
<ul>
<li>Walls up to <strong>3.5 m</strong> high and a ridge up to <strong>4.2 m</strong>.</li>
<li>Located <strong>behind the street setback</strong>.</li>
<li>Built on the side or rear boundary, or 1 m from a secondary street, for no more than <strong>12 m</strong> along any boundary.</li>
<li>The roof at least <strong>500 mm</strong> from every boundary.</li>
<li>All other R-Code deemed-to-comply rules met.</li>
<li>All stormwater kept on your lot.</li>
</ul>

<h2>Carports in front of the house</h2>
<p>The exemption only covers carports behind the street setback. A carport closer to the street needs planning approval, assessed against the R-Codes. Check your setback with the <a href="/front-setback-carport-calculator">front setback calculator</a>.</p>

<h2>Other cases</h2>
<ul>
<li>Outside the Residential zone, ask the Shire's planners whether you need approval.</li>
<li>In a bushfire prone area where planning approval is required for the work, the exemption doesn't apply.</li>
<li>If you need planning approval, get it before you lodge the building permit.</li>
</ul>

<h2>Applying</h2>
<p>Use the Shire's BA2 Class 10 checklist. Include a site plan at 1:200, elevations at 1:100, framing and footing details, and a BAL assessment if you're in a bushfire prone area. Email a PDF or lodge in person. Uncertified permits take up to 25 business days, certified up to 10. Councils vary, so check your lot. See the <a href="/carport-site-plan">carport site plan guide</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Dardanup?",
     "Yes. Carports are Class 10a buildings and need a building permit."),
    ("Does a carport need planning approval in Dardanup?",
     "Not in the Residential zone if it is behind the street setback and meets the CP091 height, boundary and R-Code rules."),
    ("Can I build a carport on the boundary in Dardanup?",
     "Yes, for up to 12 m along a side or rear boundary, with the roof at least 500 mm from the boundary."),
    ("How long does a carport permit take in Dardanup?",
     "Up to 25 business days uncertified or 10 business days certified."),
]


def page(S):
    return {"path": "shire-of-dardanup-carport-rules.html", "published": "2026-12-25", "type": "Council guide", "icon": "pin",
            "card": "Shire of Dardanup carport rules: permits, the planning exemption, boundary limits and applying.",
            "title": "Shire of Dardanup Carport Rules (2026)",
            "desc": "Shire of Dardanup carport rules: building permit needed, CP091 planning exemption behind the street setback, 3.5 m walls, 12 m boundary length, 500 mm roof setback and how to apply.",
            "eyebrow": "Council guide", "h1": "Shire of Dardanup carport rules", "crumb": "Dardanup carports",
            "answer": "<p>In the Shire of Dardanup, every carport big enough for a car needs a <strong>building permit</strong>. In the Residential zone it usually needs <strong>no planning approval</strong> if it sits behind the street setback, walls are under 3.5 m, and boundary walls run no more than 12 m.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback calculator"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("CP091 Local Planning Policy: Exempted Development, Shire of Dardanup", "https://www.dardanup.wa.gov.au/documents/435/cp091-local-planning-policy-exempted-development"),
                        ("Building applications and forms, Shire of Dardanup", "https://www.dardanup.wa.gov.au/development-and-planning/building/building-applications.aspx")]}
