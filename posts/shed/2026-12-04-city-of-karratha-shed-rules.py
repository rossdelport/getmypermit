BODY = """
<h2>Every shed needs a permit</h2>
<p>The City of Karratha's outbuildings sheet says a building permit is needed for <strong>all</strong> outbuildings, with no small-shed exemption. Karratha is in a cyclone area, so the usual "10 m² and under" rule you see in Perth doesn't help here. Either the owner or the builder can apply.</p>

<h2>Built for cyclones</h2>
<ul>
<li>Every shed must be designed for <strong>Region D, Terrain Category 2</strong> cyclonic winds.</li>
<li>A structural engineer must check and certify the design, and say so on the drawings.</li>
<li>Roller doors need certification that they meet the garage door standard and the cyclone wind loads.</li>
<li>Walls are usually brick, steel or timber framed, with a steel sheet roof.</li>
</ul>

<h2>How big can it be?</h2>
<ul>
<li>All outbuildings together: up to <strong>10% of your block</strong>, to a maximum of <strong>120 m²</strong>.</li>
<li>Walls up to <strong>2.7 m</strong> high.</li>
<li>Roof peak up to <strong>4.5 m</strong>.</li>
</ul>
<p>Bigger or taller sheds need a "Codes variation" through the City's planning team. Check your numbers with the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Setbacks</h2>
<p>Sheds follow the R-Codes setbacks for your lot. These usually depend on wall height and length, so councils vary in how they apply them.</p>

<h2>What to lodge</h2>
<ul>
<li>Floor plan and elevations at 1:100 or larger.</li>
<li>A full site plan at 1:200 or larger, showing boundaries, other buildings, heights and setbacks. See <a href="/shed-site-plan">shed site plans</a>.</li>
<li>Structural details of all materials and fixings, with the engineer's certification.</li>
<li>A BA1 (certified) or BA2 (uncertified) form.</li>
</ul>
<p>The City's sheet was last reviewed in 2014, so check current details with Building Services on 9186 8555. Not sure what class your shed is? Read <a href="/what-is-a-class-10a-building">what is a Class 10a building</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a small shed in Karratha?",
     "Yes. The City says every outbuilding needs a building permit, whatever the size."),
    ("Does a shed in Karratha need an engineer?",
     "Yes. The design must be certified for Region D, Terrain Category 2 cyclonic winds."),
    ("How big can a shed be in Karratha?",
     "All outbuildings together up to 10% of the block or 120 m², with walls up to 2.7 m and a ridge up to 4.5 m."),
    ("Can I build a bigger shed in Karratha?",
     "Possibly, by applying for a Codes variation through the City's planning team."),
]


def page(S):
    return {"path": "city-of-karratha-shed-rules.html", "published": "2026-12-04", "type": "Council guide", "icon": "pin",
            "card": "City of Karratha shed rules: every shed needs a permit, cyclone engineering, the 10% or 120 m² size cap and 2.7 m walls.",
            "title": "City of Karratha Shed Rules (2026)",
            "desc": "City of Karratha shed rules: building permit for all outbuildings, Region D cyclone engineering, roller door certification, 10% or 120 m² size limit, 2.7 m walls and 4.5 m ridge.",
            "eyebrow": "Council guide", "h1": "City of Karratha shed rules", "crumb": "Karratha shed rules",
            "answer": "<p>In the City of Karratha, <strong>every</strong> shed needs a building permit and an engineer's design for Region D cyclonic winds. All sheds together can cover up to <strong>10% of the block</strong> (max <strong>120 m²</strong>), with walls up to 2.7 m and a ridge up to 4.5 m.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-site-plan", "Shed site plan"), ("/what-is-a-class-10a-building", "What is a Class 10a building")],
            "sources": [("Outbuildings information sheet BS-0026, City of Karratha", "https://www.karratha.wa.gov.au/sites/default/files/uploads/BS-0026%20Outbuildings.pdf")]}
