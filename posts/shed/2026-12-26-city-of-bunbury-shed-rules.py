BODY = """
<h2>Do you need a building permit for a shed?</h2>
<p>Usually yes. In the City of Bunbury, as across WA, only a freestanding shed of <strong>10 m&sup2; or less</strong> and no more than 2.4 m high skips the building permit. See the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Sizes allowed without planning approval</h2>
<p>The City's Local Planning Policy 3.4 (updated February 2025) changes the R-Code limits for sheds. A shed that meets it needs no planning approval, unless your lot is in a heritage-protected place.</p>
<table>
<tr><th>Lot size</th><th>Total shed area</th><th>Max wall</th><th>Max ridge</th></tr>
<tr><td>Up to 500 m&sup2;</td><td>60 m&sup2;</td><td>3.0 m</td><td>4.2 m</td></tr>
<tr><td>501 to 600 m&sup2;</td><td>65 m&sup2;</td><td>3.0 m</td><td>4.2 m</td></tr>
<tr><td>601 to 700 m&sup2;</td><td>70 m&sup2;</td><td>3.0 m</td><td>4.5 m</td></tr>
<tr><td>701 to 800 m&sup2;</td><td>75 m&sup2;</td><td>3.0 m</td><td>4.5 m</td></tr>
<tr><td>Over 800 m&sup2;</td><td>80 m&sup2;</td><td>3.0 m</td><td>4.5 m</td></tr>
</table>
<p>The area is the total of all sheds on the lot. If the shed matches the colours and materials of your house, walls can go up to <strong>3.5 m</strong>.</p>

<h2>Other rules</h2>
<ul>
<li>Not attached to the house, and not lived in.</li>
<li>Not in the street setback area.</li>
<li>Doesn't reduce the open space, garden, landscaping, tree or outdoor living area the R-Codes require.</li>
<li>Boundary setbacks as per the R-Codes.</li>
<li>No sheds on vacant residential land. A house must be there first.</li>
<li>Keep the right distance from any septic system.</li>
</ul>
<p>Anything outside these limits needs planning approval, where the City checks it against the R-Code design principles. Get that before the building permit. See the <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>Questions</h2>
<p>Call the City on 9792 7000 and ask for a planner. Councils vary, so check your lot before you buy a kit. See <a href="/shed-vs-garage">shed vs garage</a>.</p>
"""

FAQS = [
    ("How big can a shed be in Bunbury without planning approval?",
     "60 m2 on lots up to 500 m2, rising to 80 m2 on lots over 800 m2, counting all sheds on the lot."),
    ("How high can a shed be in Bunbury?",
     "Walls up to 3.0 m, or 3.5 m if it matches the house, with a ridge of 4.2 m to 4.5 m depending on lot size."),
    ("Do I need a building permit for a shed in Bunbury?",
     "Yes, unless it is freestanding, 10 m2 or less and no more than 2.4 m high."),
    ("Can I build a shed on vacant land in Bunbury?",
     "No. The City's policy doesn't allow sheds on vacant residential land."),
]


def page(S):
    return {"path": "city-of-bunbury-shed-rules.html", "published": "2026-12-26", "type": "Council guide", "icon": "pin",
            "card": "City of Bunbury shed rules: sizes by lot, wall and ridge heights, setbacks and permits.",
            "title": "City of Bunbury Shed Rules (2026)",
            "desc": "City of Bunbury shed rules from LPP 3.4: 60 to 80 m2 by lot size, 3.0 m walls (3.5 m if matching the house), 4.2 to 4.5 m ridge, no sheds on vacant land, and building permits.",
            "eyebrow": "Council guide", "h1": "City of Bunbury shed rules", "crumb": "Bunbury sheds",
            "answer": "<p>In the City of Bunbury, sheds up to <strong>60 m&sup2;</strong> (lots up to 500 m&sup2;) or <strong>80 m&sup2;</strong> (lots over 800 m&sup2;) usually need no planning approval if walls stay under 3.0 m and they're out of the street setback. Most sheds still need a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/shed-vs-garage", "Shed vs garage")],
            "sources": [("Local Planning Policy 3.4 Outbuildings and Minor Structures, City of Bunbury", "https://cdnng.bunbury.wa.gov.au/wp-content/uploads/2025/02/Adopted-Local-Planning-Policy-3.4-Outbuildings-and-Minor-Structures-date-25-February-2025.pdf"),
                        ("Exempted Building Permits, City of Bunbury", "https://cdnng.bunbury.wa.gov.au/wp-content/uploads/2022/09/Exempted-Building-Permits.pdf")]}
