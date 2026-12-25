BODY = """
<h2>Do you need a building permit for a carport?</h2>
<p>Yes. In the City of Bunbury only a freestanding structure of 10 m&sup2; or less and no more than 2.4 m high is exempt, which is too small for a car. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>When you don't need planning approval</h2>
<p>The City's Local Planning Policy 3.4 (updated February 2025) says a carport needs no planning approval if it:</p>
<ul>
<li>Has walls or posts no higher than <strong>3.0 m</strong> and a roof no higher than <strong>4.2 m</strong>.</li>
<li>Meets the R-Code primary and secondary street setbacks.</li>
<li>Meets the R-Code open space and site cover rules.</li>
</ul>
<p>This doesn't apply in a heritage-protected place.</p>

<h2>Carports in the front setback</h2>
<p>Under the R-Codes, a carport can sit up to <strong>50% closer</strong> to the street than the normal front setback if it is no wider than <strong>60% of your lot frontage</strong> and its roof pitch, colours and materials suit the house. Check yours with the <a href="/front-setback-carport-calculator">front setback calculator</a>.</p>

<h2>Carports on the boundary</h2>
<p>Posts can go right on the side or rear boundary if the carport is:</p>
<ul>
<li>No more than <strong>10 m long</strong> and 3 m high at the posts.</li>
<li>Behind the street setback.</li>
<li>Built with eaves, gutters and roof at least <strong>450 mm</strong> from the boundary.</li>
</ul>
<p>Any post within 1 m of a side or rear boundary counts as being on the boundary.</p>

<h2>If you don't meet the rules</h2>
<p>Apply for planning approval first, then the building permit. Speak to a planner on 9792 7000. Councils vary, so check your lot. See the <a href="/carport-site-plan">carport site plan guide</a>.</p>
"""

FAQS = [
    ("Do I need planning approval for a carport in Bunbury?",
     "Not if posts are under 3.0 m, the roof under 4.2 m, and it meets the R-Code setback, open space and site cover rules."),
    ("Can a carport go on the boundary in Bunbury?",
     "Yes, for up to 10 m long behind the street setback, with the roof at least 450 mm from the boundary."),
    ("How close to the street can a carport be in Bunbury?",
     "Up to 50% inside the normal front setback, if it is no wider than 60% of the frontage and matches the house."),
    ("Do I need a building permit for a carport in Bunbury?",
     "Yes. Only structures of 10 m2 or less and 2.4 m high are exempt."),
]


def page(S):
    return {"path": "city-of-bunbury-carport-rules.html", "published": "2026-12-26", "type": "Council guide", "icon": "pin",
            "card": "City of Bunbury carport rules: heights, front setback, boundary carports and permits.",
            "title": "City of Bunbury Carport Rules (2026)",
            "desc": "City of Bunbury carport rules from LPP 3.4: 3.0 m posts, 4.2 m roof, 50% front setback reduction, nil boundary setback up to 10 m with roof 450 mm back, and building permits.",
            "eyebrow": "Council guide", "h1": "City of Bunbury carport rules", "crumb": "Bunbury carports",
            "answer": "<p>In the City of Bunbury, a carport needs a <strong>building permit</strong>, but usually <strong>no planning approval</strong> if posts are under 3.0 m, the roof under 4.2 m, and it meets the R-Code setbacks. Posts can sit on the boundary for up to 10 m with the roof 450 mm back.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback calculator"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Local Planning Policy 3.4 Outbuildings and Minor Structures, City of Bunbury", "https://cdnng.bunbury.wa.gov.au/wp-content/uploads/2025/02/Adopted-Local-Planning-Policy-3.4-Outbuildings-and-Minor-Structures-date-25-February-2025.pdf"),
                        ("Exempted Building Permits, City of Bunbury", "https://cdnng.bunbury.wa.gov.au/wp-content/uploads/2022/09/Exempted-Building-Permits.pdf")]}
