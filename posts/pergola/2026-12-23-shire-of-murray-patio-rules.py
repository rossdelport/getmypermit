BODY = """
<h2>Patio or pergola?</h2>
<p>The Shire of Murray defines them like this:</p>
<ul>
<li><strong>Patio:</strong> open sided with a roof that keeps water out. Gazebos and thatched shelters count as patios too.</li>
<li><strong>Pergola:</strong> open sided, with only wide-spaced battens, lattice or shade cloth on top.</li>
</ul>
<p>See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you don't need a building permit</h2>
<p>A "minor" patio under <strong>10 m&sup2;</strong> and up to 2.4 m high, or a "minor" pergola under <strong>20 m&sup2;</strong> and up to 2.4 m high, usually needs no permit if it meets the setbacks. Only <strong>one</strong> such minor patio or pergola is allowed on a lot without a permit. Everything else needs a building permit first.</p>

<h2>Setbacks</h2>
<ul>
<li><strong>Residential lots:</strong> posts can usually go right to the boundary, but the roof can't come closer than <strong>900 mm</strong> to it. See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</li>
<li><strong>Special Rural and Rural Residential lots:</strong> inside the building envelope, or set back as the scheme says (often 20 m).</li>
<li>Posts at least 1.8 m from leach drains and 1.2 m from septic tanks.</li>
</ul>

<h2>Planning approval</h2>
<p>Check with the Shire's planners first, as some structures need both planning approval and a building permit. In residential areas, a patio added to a house usually needs no planning approval if it meets the rules. On Rural Residential lots, the Shire's 2026 Exemptions policy lets patios, carports and pergolas skip planning approval if they meet the zone's standards, like staying in the building envelope.</p>

<h2>What to lodge</h2>
<ul>
<li>BA1 or BA2 form signed by the builder.</li>
<li>Site plan with setbacks, other buildings, septic and leach drains, and any building envelope.</li>
<li>Floor plan and section at 1:200. An engineer must sign the section if the span is over <strong>6 m</strong>.</li>
<li>Fees: minimum $121 plus a $61.65 levy. Over $50,000 needs a registered builder or owner-builder approval.</li>
</ul>
<p>The Shire's fact sheet includes example steel and timber details for spans up to 6 m. See <a href="/patio-plans-for-council">patio plans for council</a>. Councils vary, so check your lot.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Murray?",
     "Yes, unless it is a minor patio under 10 m2 and up to 2.4 m high. Only one minor patio or pergola is allowed per lot without a permit."),
    ("How close to the boundary can a patio be in Murray?",
     "On residential lots, posts can usually go to the boundary, but the roof must stay 900 mm back."),
    ("When does a patio need an engineer in Murray?",
     "When the span is over 6 m, or if the building surveyor thinks the details may not be strong enough."),
    ("Do pergolas need a permit in Murray?",
     "Not if it is under 20 m2, no more than 2.4 m high and meets the setbacks."),
]


def page(S):
    return {"path": "shire-of-murray-patio-rules.html", "published": "2026-12-23", "type": "Council guide", "icon": "pin",
            "card": "Shire of Murray patio and pergola rules: minor structures, 900 mm roof setback, rural lots and plans.",
            "title": "Shire of Murray Patio Rules (2026)",
            "desc": "Shire of Murray patio and pergola rules: permit-free minor sizes, 900 mm roof setback, rural residential lots, planning exemptions, engineer over 6 m span and fees.",
            "eyebrow": "Council guide", "h1": "Shire of Murray patio rules", "crumb": "Murray patios",
            "answer": "<p>In the Shire of Murray, most patios need a <strong>building permit</strong>. One minor patio under 10 m&sup2; (or pergola under 20 m&sup2;), up to 2.4 m high, is allowed per lot without one. On residential lots the roof must stay <strong>900 mm</strong> from the boundary.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/patio-on-boundary-wa", "Patios on the boundary"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Patios and Pergolas fact sheet, Shire of Murray", "https://www.murray.wa.gov.au/documents/179/patios-and-pergolas"),
                        ("Local Planning Policy: Exemptions from Development Approval, Shire of Murray", "https://www.murray.wa.gov.au/documents/836/exemptions-from-development-approval-local-planning-policy")]}
