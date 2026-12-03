BODY = """
<h2>Patio or pergola?</h2>
<p>The City of Karratha says a patio is an open-sided area with a <strong>solid roof</strong>. A pergola has a roof cover that lets water through. More in <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>Every patio needs a permit</h2>
<p>The City's patios sheet (reviewed September 2023) says a building permit is needed for <strong>all</strong> patios. Either the owner or the builder can apply.</p>

<h2>What to lodge</h2>
<ul>
<li>Floor plan and elevations at 1:100 or larger.</li>
<li>A full site plan at 1:200 or larger, showing the patio against the boundaries and other buildings.</li>
<li>Engineer-certified plans of the design.</li>
</ul>
<p>Karratha is a cyclone area, so the engineer's design matters. Our <a href="/patio-plans-for-council">patio plans for council</a> guide explains each drawing.</p>

<h2>How close to the boundary?</h2>
<p>The building code allows a patio <strong>900 mm</strong> from the boundary. But the City says its planning rules usually want <strong>1 m or more</strong>, depending on the patio's height. If you want less than 1 m, you'll likely need to apply to planning first. See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</p>
<p>The City also points to the R-Codes and its Planning Policy DP7 for size and location rules.</p>

<h2>Contact</h2>
<p>City of Karratha Building Services: (08) 9186 8555 or building.user@karratha.wa.gov.au.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Karratha?",
     "Yes. The City says all patios need a building permit."),
    ("Does a Karratha patio need engineering?",
     "Yes. The City asks for engineer-certified plans with every patio application."),
    ("How close to the fence can a patio be in Karratha?",
     "Usually 1 m or more. Less than 1 m will likely need a planning application."),
    ("What's the difference between a patio and a pergola in Karratha?",
     "A patio has a solid roof. A pergola has a roof cover that lets water through."),
]


def page(S):
    return {"path": "city-of-karratha-patio-rules.html", "published": "2026-12-04", "type": "Council guide", "icon": "pin",
            "card": "City of Karratha patio rules: every patio needs a permit, engineer-certified plans, and the 1 m boundary setback.",
            "title": "City of Karratha Patio Rules (2026)",
            "desc": "City of Karratha patio rules: building permit for all patios, engineer-certified plans, 1 m boundary setback, site and floor plan scales, and patio vs pergola.",
            "eyebrow": "Council guide", "h1": "City of Karratha patio rules", "crumb": "Karratha patio rules",
            "answer": "<p>In the City of Karratha, <strong>every</strong> patio needs a building permit with engineer-certified plans. Patios usually need to be <strong>1 m or more</strong> from the boundary. Closer than 1 m will likely need a planning application.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/patio-plans-for-council", "Patio plans for council"), ("/patio-on-boundary-wa", "Patio on the boundary")],
            "sources": [("Patios information sheet BIS 006, City of Karratha", "https://www.karratha.wa.gov.au/system/files/bis_006_-_patios.pdf")]}
