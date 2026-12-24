BODY = """
<h2>Do you need a building permit for a patio?</h2>
<p>Usually yes. The Shire of Dardanup's checklist says only small detached patio-type structures of <strong>10 m&sup2; or less</strong> skip building approval. An open-framed pergola with a roof that lets water through, under <strong>20 m&sup2;</strong> and 2.4 m high, may not need one. A roofed patio counts as a Class 10a building. See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you don't need planning approval</h2>
<p>The Shire's Exempted Development policy (CP091, updated October 2026) says a patio in the <strong>Residential zone</strong> needs no planning approval if it:</p>
<ul>
<li>Has walls no higher than <strong>3.5 m</strong> and a ridge no higher than <strong>4.2 m</strong>.</li>
<li>Sits behind the street setback.</li>
<li>Is either on the side or rear boundary (nil setback) or set back 1 m from a secondary street, for no more than <strong>12 m</strong> along any boundary.</li>
<li>Has its roof at least <strong>500 mm</strong> from all boundaries.</li>
<li>Meets all other R-Code deemed-to-comply rules.</li>
<li>Keeps all stormwater, including roof water, on your lot.</li>
</ul>
<p>The exemption doesn't apply in a bushfire prone area where planning approval is required for the work. Outside the Residential zone, or if you can't meet these rules, apply for planning approval first. See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</p>

<h2>Applying for the building permit</h2>
<ul>
<li>Use the Shire's BA2 Class 10 checklist and the BA2 form, or go certified with a BA1 and BA3.</li>
<li>Include a site plan at 1:200 and elevations at 1:100 with heights from natural ground level, plus framing and footing details.</li>
<li>Include a BAL assessment if you're in a bushfire prone area.</li>
<li>Email a PDF to the Shire or lodge in person. The Shire calls you to pay.</li>
</ul>
<p>Uncertified permits take up to 25 business days, certified up to 10. Councils vary, so check your lot. See <a href="/patio-plans-for-council">patio plans for council</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Dardanup?",
     "Usually yes. Only detached patio-type structures of 10 m2 or less skip building approval."),
    ("Can I build a patio on the boundary in Dardanup?",
     "In the Residential zone, yes without planning approval, for up to 12 m along a boundary, with the roof 500 mm back."),
    ("How high can a patio be in Dardanup without planning approval?",
     "Walls up to 3.5 m and a ridge up to 4.2 m in the Residential zone."),
    ("Do I need a permit for a pergola in Dardanup?",
     "An open pergola with a permeable cover under 20 m2 and 2.4 m high may not need one."),
]


def page(S):
    return {"path": "shire-of-dardanup-patio-rules.html", "published": "2026-12-25", "type": "Council guide", "icon": "pin",
            "card": "Shire of Dardanup patio rules: permit-free sizes, boundary patios, heights and applying.",
            "title": "Shire of Dardanup Patio Rules (2026)",
            "desc": "Shire of Dardanup patio and pergola rules: when a building permit is needed, the CP091 planning exemption with 3.5 m walls, 12 m on the boundary and 500 mm roof setback, and how to apply.",
            "eyebrow": "Council guide", "h1": "Shire of Dardanup patio rules", "crumb": "Dardanup patios",
            "answer": "<p>In the Shire of Dardanup, most patios need a <strong>building permit</strong>. In the Residential zone, a patio usually needs <strong>no planning approval</strong> if walls are under 3.5 m, it's behind the street setback, and any boundary wall runs no more than 12 m with the roof 500 mm back.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/patio-on-boundary-wa", "Patios on the boundary"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("CP091 Local Planning Policy: Exempted Development, Shire of Dardanup", "https://www.dardanup.wa.gov.au/documents/435/cp091-local-planning-policy-exempted-development"),
                        ("BA2 Class 10 Uncertified Building Application Checklist, Shire of Dardanup", "https://www.dardanup.wa.gov.au/Profiles/dardanup/Assets/ClientData/Documents/Building/BA2_-_Class_10_-_Uncertified_Building_Application_Checklist.pdf")]}
