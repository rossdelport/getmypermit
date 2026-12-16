BODY = """
<h2>What counts as an outbuilding?</h2>
<p>The City of Vincent treats an outbuilding as an enclosed, non-habitable structure separate from the house. That includes sheds and detached garages.</p>

<h2>Small shed rules</h2>
<p>A small outbuilding can usually go ahead without development approval if it meets all of these:</p>
<ul>
<li>Only <strong>1</strong> per site.</li>
<li>Up to <strong>10 m²</strong> in floor area.</li>
<li>Wall and ridge height up to <strong>2.7 m</strong>.</li>
<li>No more than 2 walls on boundaries.</li>
<li>Not in the front or side street setback, and doesn't reduce required open space.</li>
</ul>
<p>Check yours with our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Larger or extra sheds</h2>
<ul>
<li>All outbuildings together up to <strong>60 m²</strong> or 10% of the site, whichever is less.</li>
<li>Wall height up to <strong>2.4 m</strong> and ridge height up to <strong>4.2 m</strong>.</li>
<li>Setbacks follow the R-Codes. A 1 m to 1.5 m side setback is usually fine.</li>
<li>A large outbuilding on a boundary needs development approval.</li>
</ul>

<h2>When you need development approval</h2>
<p>A shed that meets every rule above on a single house or grouped dwelling lot usually doesn't need development approval. Heritage-listed properties always do. The City has 60 days to decide, or 90 if neighbours are consulted.</p>

<h2>Building permit</h2>
<p>A freestanding Class 10a shed up to <strong>10 m²</strong> and up to <strong>2.4 m</strong> high doesn't need a building permit. Most bigger sheds do. See <a href="/what-is-a-class-10a-building">what is a Class 10a building</a> and our <a href="/shed-permit-checklist">shed permit checklist</a>.</p>
<p>Contact the City on 9273 6000 to check your lot. Councils vary, so confirm before you build.</p>
"""

FAQS = [
    ("How big can a shed be in Vincent without approval?",
     "One small outbuilding up to 10 m² and 2.7 m high usually needs no development approval if it's out of street setbacks and doesn't cut open space."),
    ("What is the maximum shed size in the City of Vincent?",
     "All outbuildings together up to 60 m² or 10% of the site, whichever is less, with walls up to 2.4 m and a ridge up to 4.2 m."),
    ("Do I need a building permit for a shed in Vincent?",
     "Not for a freestanding shed up to 10 m² and 2.4 m high. Larger sheds usually need one."),
    ("Can I build a shed on the boundary in Vincent?",
     "A small outbuilding can sit on up to 2 boundaries. A large one on a boundary needs development approval."),
]


def page(S):
    return {"path": "city-of-vincent-shed-rules.html", "published": "2026-12-17", "type": "Council guide", "icon": "pin",
            "card": "City of Vincent shed rules: size, height, setbacks and when you need approval.",
            "title": "City of Vincent Shed Rules (2026)",
            "desc": "City of Vincent shed and outbuilding rules: 10 m² small shed limits, 60 m² total, wall and ridge heights, boundary setbacks, development approval and building permits.",
            "eyebrow": "Council guide", "h1": "City of Vincent shed rules", "crumb": "Vincent shed rules",
            "answer": "<p>In the City of Vincent, one small shed up to <strong>10 m²</strong> and <strong>2.7 m</strong> high usually needs no development approval. Larger sheds can total up to <strong>60 m²</strong> or 10% of the site, with walls up to 2.4 m and a ridge up to 4.2 m.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/what-is-a-class-10a-building", "What is a Class 10a building")],
            "sources": [("Planning Information Sheet: Outbuildings (August 2022), City of Vincent", "https://www.vincent.wa.gov.au/Profiles/vincent/Assets/ClientData/Planning_Information_Sheets/Planning_Information_Sheet_-_Outbuildings_-__August_2022_.pdf")]}
