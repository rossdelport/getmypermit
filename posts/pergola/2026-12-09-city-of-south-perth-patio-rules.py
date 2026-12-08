BODY = """
<h2>Do patios need a building permit in South Perth?</h2>
<p>The City of South Perth lists decking, patios, verandahs, gazebos and pergolas among the work that needs a building permit, and says you must have it before you start. Under WA's building rules, a small freestanding patio (10 m² or less and no more than 2.4 m high) is usually exempt. Check with Building Services on 9474 0777 if you're unsure. See <a href="/attached-vs-freestanding-patio">attached vs freestanding patios</a>.</p>

<h2>Patio or pergola matters</h2>
<p>The City says there's a "critical difference" between a patio and a pergola under its Town Planning Scheme No. 6 and the R-Codes, because it changes which approvals you need. In general, a patio has a solid roof and a pergola has an open or see-through one. More in <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you also need development approval</h2>
<p>If your patio needs development (planning) approval, the City recommends getting it <strong>before</strong> you lodge the building permit. Its patio checklist asks for:</p>
<ul>
<li>The application form signed by all owners (strata built before 1985 need strata minutes or all owners' signatures).</li>
<li>3 scaled copies of a site plan (1:200 or 1:100) showing the house, other structures, trees, retaining walls and open space.</li>
<li>3 copies of floor plans (1:100) and elevations (1:100 or 1:150) showing the patio's height and roof shape.</li>
<li>3 copies of a materials and colours specification.</li>
<li>Neighbour details if the patio floor is more than 0.5 m above ground.</li>
<li>Shadow diagrams if there's a boundary (parapet) wall.</li>
</ul>
<p>Land near Canning Highway, Manning Road or Kent Street, or on a regional reserve, may also need an MRS Form 1.</p>

<h2>Lodging and bonds</h2>
<p>Building permits are lodged through the City's mySouthPerth online portal. The City also runs a road reserve bond, refunded on application after the work. Building fees are listed in its fees and charges. For a deck, see <a href="/deck-height-rules">deck height rules</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in South Perth?",
     "Usually. The City lists patios as needing a building permit, unless it's a small freestanding patio that's exempt."),
    ("Do I need planning approval for a patio in South Perth?",
     "Sometimes. If you do, the City advises getting it before lodging the building permit."),
    ("How many copies of plans does South Perth need for a patio?",
     "Its development approval checklist asks for 3 scaled copies of the site plan, floor plan, elevations and specifications."),
    ("How do I lodge a building permit in South Perth?",
     "Through the City's mySouthPerth online portal. Call 9474 0777 with questions."),
]


def page(S):
    return {"path": "city-of-south-perth-patio-rules.html", "published": "2026-12-09", "type": "Council guide", "icon": "pin",
            "card": "City of South Perth patio rules: when a permit is needed, patio vs pergola, the planning checklist and how to lodge.",
            "title": "City of South Perth Patio Rules (2026)",
            "desc": "City of South Perth patio and pergola rules: building permit requirements, the patio vs pergola difference, the development approval checklist, plan copies and how to lodge online.",
            "eyebrow": "Council guide", "h1": "City of South Perth patio rules", "crumb": "South Perth patio rules",
            "answer": "<p>In the City of South Perth, patios, pergolas, verandahs and decks need a building permit before work starts, unless the patio is small and exempt. If planning approval is also needed, get it first. The City's checklist asks for 3 copies of scaled plans.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/attached-vs-freestanding-patio", "Attached vs freestanding patios"), ("/deck-height-rules", "Deck height rules")],
            "sources": [("Building Approvals, City of South Perth", "https://southperth.wa.gov.au/development/building/building-approvals"),
                        ("Proposed Patio Addition: Checklist for Development Approval, City of South Perth", "https://southperth.wa.gov.au/docs/default-source/4-develop/development-applications/application-process/proposed-patio-addition-to-existing-dwellings---checklist-for-development-approval.pdf?sfvrsn=534ffebd_4")]}
