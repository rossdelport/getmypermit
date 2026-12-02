BODY = """
<h2>What needs a building permit in Cottesloe</h2>
<p>The Town of Cottesloe's "Do I need a building permit?" sheet says you <strong>do</strong> need one for:</p>
<ul>
<li>House additions, structural changes and anything that touches load-bearing walls.</li>
<li>Re-roofing (all re-roofing, says the Town).</li>
<li>Carports, garages and sheds that are attached to the house, over <strong>10 m²</strong>, made of masonry, built on vacant land, or closer to the street than the house.</li>
<li>Outbuildings over <strong>2.4 m</strong> high within 1 m of a boundary, or over <strong>3 m</strong> high when 1 m or more from the boundary.</li>
<li>Verandahs, decks and shade sails. A waterproof sail counts as a verandah, a mesh sail as a pergola.</li>
<li>Pools and spas deeper than <strong>300 mm</strong>, and pool fences.</li>
<li>Retaining walls over <strong>150 mm</strong>.</li>
<li>Masonry fences, any fence in the front setback, and side or rear fences over 2.4 m.</li>
<li>Demolition, reblocking, change of use, structural window work and most signs.</li>
</ul>
<p>Not sure which form to use? See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>What doesn't need one</h2>
<ul>
<li>A freestanding shed or patio of <strong>10 m² or less</strong> and no more than <strong>2.4 m</strong> high.</li>
<li>A pergola no more than 2.4 m high and <strong>20 m² or less</strong> (outside wind regions C and D).</li>
<li>Side or rear fences up to <strong>1.8 m</strong> that aren't masonry and sit behind the front setback.</li>
<li>Non-structural kitchen, bathroom or laundry updates, and like-for-like window replacement.</li>
<li>Wood heaters, though a licensed plumber must install them.</li>
<li>Demolishing a small freestanding Class 10 building under 40 m² that isn't masonry, asbestos or heritage listed.</li>
</ul>
<p>More examples in <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Planning approval and easements</h2>
<p>A building permit is separate from planning approval. For single houses, the Town runs a free "Clause 61A deemed-to-comply check" that tells you whether your plans meet the R-Codes, so you can go straight to a building permit. If you want to build over a service easement (for example sewer or water), you may need that authority's consent first.</p>

<h2>After you build</h2>
<p>The builder named on the permit lodges a BA7 notice of completion when the work is done. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a small shed in Cottesloe?",
     "Not if it's freestanding, 10 m² or less and no more than 2.4 m high. Bigger, attached or masonry sheds need one."),
    ("Does re-roofing need a building permit in Cottesloe?",
     "Yes. The Town's sheet lists all re-roofing as needing a permit."),
    ("Do I need a permit for a fence in Cottesloe?",
     "Masonry fences, pool fences, fences in the front setback and side or rear fences over 2.4 m need one. Non-masonry side or rear fences up to 1.8 m behind the front setback don't."),
    ("What is the Clause 61A check?",
     "A check by the Town that your single house plans meet the R-Codes deemed-to-comply rules, so you know whether you can skip planning approval and go straight to a building permit."),
]


def page(S):
    return {"path": "town-of-cottesloe-building-permits.html", "published": "2026-12-03", "type": "Council guide", "icon": "pin",
            "card": "Town of Cottesloe building permits: what needs one, what's exempt (10 m² sheds, 20 m² pergolas, 1.8 m fences), re-roofing, pools and the Clause 61A check.",
            "title": "Town of Cottesloe Building Permits (2026)",
            "desc": "Town of Cottesloe building permit rules: what needs a permit, what's exempt, re-roofing, fences, pools over 300 mm, retaining walls over 150 mm and the Clause 61A planning check.",
            "eyebrow": "Council guide", "h1": "Town of Cottesloe building permits", "crumb": "Cottesloe building permits",
            "answer": "<p>In the Town of Cottesloe you need a building permit for additions, all re-roofing, sheds or carports over <strong>10 m²</strong>, decks, verandahs, pools over 300 mm and retaining walls over 150 mm. Small freestanding sheds (10 m² or less, 2.4 m high) and pergolas up to 20 m² don't need one.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Do I need a building permit?, Town of Cottesloe", "https://www.cottesloe.wa.gov.au/Profiles/cottesloe/Assets/ClientData/Do-I-need-a-Building-Permit.pdf"),
                        ("Development approval exemptions for single houses (Clause 61A check), Town of Cottesloe", "https://www.cottesloe.wa.gov.au/develop-build/planning/planning-forms-fees-and-checklists/development-approval-exemptions-for-single-houses-clause-61a-deemed-to-comply-check.aspx")]}
