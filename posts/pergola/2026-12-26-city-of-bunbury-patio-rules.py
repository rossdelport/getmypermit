BODY = """
<h2>Do you need a building permit for a patio?</h2>
<p>Usually yes. In the City of Bunbury only a freestanding patio of <strong>10 m&sup2; or less</strong> and no more than 2.4 m high is exempt. A pergola with no roof, just open weave cover that lets water through, isn't counted as a roofed building. See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you don't need planning approval</h2>
<p>The City's Local Planning Policy 3.4 (updated February 2025) says a patio needs no planning approval if it:</p>
<ul>
<li>Has walls or posts no higher than <strong>3.0 m</strong> and a roof no higher than <strong>4.2 m</strong>.</li>
<li>Meets the R-Code street setbacks, open space and site cover rules.</li>
<li>Leaves at least <strong>two thirds</strong> of your required outdoor living area or main garden area without a permanent roof.</li>
</ul>
<p>This doesn't apply if your home is in a heritage-protected place.</p>

<h2>Patios on the boundary</h2>
<p>You can put the posts right on the side or rear boundary (nil setback) if the patio is:</p>
<ul>
<li>No more than <strong>10 m long</strong> and 3 m high at the posts.</li>
<li>Behind the street setback.</li>
<li>Built with its eaves, gutters and roof at least <strong>450 mm</strong> from the boundary.</li>
</ul>
<p>The policy counts any wall or post within 1 m of a side or rear boundary as being on the boundary. See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</p>

<h2>If you don't meet the rules</h2>
<p>Apply for planning approval. The City checks it against the R-Code design principles, and may ask your neighbours for comment. Get planning approval before you lodge the building permit. Call 9792 7000 to speak to a planner. Councils vary, so check your lot. See <a href="/patio-plans-for-council">patio plans for council</a>.</p>
"""

FAQS = [
    ("Do I need planning approval for a patio in Bunbury?",
     "Not if posts are under 3.0 m, the roof under 4.2 m, and it meets the R-Code setback, open space and outdoor living rules."),
    ("Can I build a patio on the boundary in Bunbury?",
     "Yes, for up to 10 m long behind the street setback, with the roof and gutters at least 450 mm from the boundary."),
    ("How much of my backyard can a patio cover in Bunbury?",
     "At least two thirds of the required outdoor living or main garden area must stay without a permanent roof."),
    ("Do I need a building permit for a patio in Bunbury?",
     "Yes, unless it is freestanding, 10 m2 or less and no more than 2.4 m high."),
]


def page(S):
    return {"path": "city-of-bunbury-patio-rules.html", "published": "2026-12-26", "type": "Council guide", "icon": "pin",
            "card": "City of Bunbury patio rules: heights, boundary patios, outdoor living area and permits.",
            "title": "City of Bunbury Patio Rules (2026)",
            "desc": "City of Bunbury patio rules from LPP 3.4: 3.0 m posts, 4.2 m roof, two thirds of outdoor living uncovered, nil boundary setback up to 10 m with roof 450 mm back, and building permits.",
            "eyebrow": "Council guide", "h1": "City of Bunbury patio rules", "crumb": "Bunbury patios",
            "answer": "<p>In the City of Bunbury, a patio usually needs <strong>no planning approval</strong> if posts are under 3.0 m, the roof under 4.2 m, and two thirds of your outdoor living area stays uncovered. Posts can sit on the boundary for up to 10 m with the roof 450 mm back. Most patios still need a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/patio-on-boundary-wa", "Patios on the boundary"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Local Planning Policy 3.4 Outbuildings and Minor Structures, City of Bunbury", "https://cdnng.bunbury.wa.gov.au/wp-content/uploads/2025/02/Adopted-Local-Planning-Policy-3.4-Outbuildings-and-Minor-Structures-date-25-February-2025.pdf"),
                        ("Exempted Building Permits, City of Bunbury", "https://cdnng.bunbury.wa.gov.au/wp-content/uploads/2022/09/Exempted-Building-Permits.pdf")]}
