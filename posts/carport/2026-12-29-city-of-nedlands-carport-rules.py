BODY = """
<h2>Do you need a building permit?</h2>
<p>Yes. A carport is a Class 10 building, so it needs a building permit unless it's tiny. In Nedlands you can apply uncertified (BA2, up to 25 working days) or certified (BA1 with a private surveyor's BA3, up to 10 working days). See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Nedlands' own carport setback rules</h2>
<p>The City's Residential Development policy (LPP 1.1) replaces the R-Code garage and carport setbacks on lots coded <strong>R10, R12.5 and R15</strong> (except St John's Wood). There, garages and carports must be set back <strong>9 m from the primary street</strong> and <strong>1.5 m from a secondary street</strong>.</p>

<h2>Carports in front of the 9 m line</h2>
<p>On those lots, an <strong>unenclosed carport</strong> can sit forward of the 9 m line without planning approval if all of these are met:</p>
<ul>
<li>It's no wider than <strong>50% of your lot frontage</strong>.</li>
<li>It keeps a clear view between the house and the street.</li>
<li>It's at least <strong>3.5 m from the primary street</strong>.</li>
<li>It's no bigger than <strong>36 m&sup2;</strong>, measured outside the posts.</li>
<li>It meets the R-Code side boundary setbacks.</li>
<li>It meets the height limits below.</li>
</ul>
<table>
<tr><th>Roof type</th><th>Max wall</th><th>Max height</th></tr>
<tr><td>Pitched roof</td><td>3.0 m</td><td>4.5 m</td></tr>
<tr><td>Flat or skillion roof</td><td>n/a</td><td>3.5 m</td></tr>
</table>
<p>Check your numbers with the <a href="/front-setback-carport-calculator">front setback calculator</a>.</p>

<h2>Other lots</h2>
<p>On higher density lots (R20 and up), the standard R-Code carport rules apply, with Nedlands' own policy changes for some clauses. If your carport doesn't meet the rules, apply for planning approval first. The City assesses it against the R-Code design principles and its local housing objectives.</p>

<h2>Before you build</h2>
<ul>
<li>Working from the verge or road (such as pumping concrete) needs a permit to use the verge.</li>
<li>A carport built without approval may need a BA13 to make it legal.</li>
</ul>
<p>Councils vary, so check your lot's R-Code. See the <a href="/carport-site-plan">carport site plan guide</a>.</p>
"""

FAQS = [
    ("How far from the street must a carport be in Nedlands?",
     "On R10 to R15 lots, 9 m from the primary street, or as close as 3.5 m for an open carport that meets the policy rules."),
    ("How big can a front carport be in Nedlands?",
     "Up to 36 m2 measured outside the posts, and no wider than half the lot frontage."),
    ("How high can a carport be in Nedlands?",
     "Pitched roof: 3.0 m walls and 4.5 m overall. Flat or skillion roof: 3.5 m overall."),
    ("Do I need a building permit for a carport in Nedlands?",
     "Yes. Apply with a BA2 (25 working days) or BA1 (10 working days)."),
]


def page(S):
    return {"path": "city-of-nedlands-carport-rules.html", "published": "2026-12-29", "type": "Council guide", "icon": "pin",
            "card": "City of Nedlands carport rules: 9 m setback, front carports up to 36 m2, heights and permits.",
            "title": "City of Nedlands Carport Rules (2026)",
            "desc": "City of Nedlands carport rules from LPP 1.1: 9 m primary street setback on R10 to R15 lots, open carports to 3.5 m from the street, 36 m2, 50% frontage, height limits and permits.",
            "eyebrow": "Council guide", "h1": "City of Nedlands carport rules", "crumb": "Nedlands carports",
            "answer": "<p>On R10 to R15 lots in the City of Nedlands, carports must usually be <strong>9 m from the street</strong>. An open carport can come as close as <strong>3.5 m</strong> if it's no more than <strong>36 m&sup2;</strong>, no wider than half the frontage and within the height limits. A building permit is always needed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback calculator"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("LPP 1.1 Residential Development, City of Nedlands", "https://www.nedlands.wa.gov.au/documents/805/11-residential-development"),
                        ("Applying for a permit, City of Nedlands", "https://www.nedlands.wa.gov.au/development/building/applying-for-a-permit.aspx")]}
