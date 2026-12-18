BODY = """
<h2>Do you need approval for a patio in Albany?</h2>
<p>The City of Albany says a patio, pergola, verandah or deck may need development approval, a building permit, or both. It depends on the size, height, design, location and whether it's attached to the house. Check before you buy materials.</p>

<h2>Check your property first</h2>
<ul>
<li>Zoning and R-Code density</li>
<li>Special control areas and heritage listing</li>
<li>Bushfire-prone land</li>
<li>Easements and drains</li>
<li>Boundary setbacks and space</li>
</ul>
<p>The City has an online property map to check these.</p>

<h2>Decks</h2>
<p>For decks more than <strong>1 m</strong> above ground, the City's guidance says the plans need structural engineering certification. Raised decks can also raise privacy and overlooking issues for neighbours. See <a href="/deck-height-rules">deck height rules</a>.</p>

<h2>Replacing an old patio?</h2>
<p>Replacing or significantly changing an existing patio, verandah, pergola or deck still may need approval. Don't assume a like-for-like swap is exempt.</p>

<h2>Water Corporation</h2>
<p>If the work could affect water or sewer pipes, you may need Water Corporation approval before you lodge.</p>

<h2>What to have before you start</h2>
<ul>
<li>Any development approval and building permit needed.</li>
<li>Water Corporation approval, where needed.</li>
<li>Engineering certification, where needed.</li>
</ul>
<p>The City has a development checklist for residential additions and a building permit checklist for Class 1a and 10 structures. See <a href="/patio-plans-for-council">patio plans for council</a> and <a href="/pergola-vs-patio">pergola vs patio</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Albany?",
     "Often. The City says you may need development approval, a building permit or both, depending on size, height, design and location."),
    ("Do decks need engineering in Albany?",
     "The City's guidance says decks more than 1 m above ground need structural engineering certification."),
    ("Do I need approval to replace a patio in Albany?",
     "It may still need approval. Replacing or significantly altering a structure isn't automatically exempt."),
    ("Do I need Water Corporation approval for a patio in Albany?",
     "Possibly, if the work could affect water or wastewater pipes."),
]


def page(S):
    return {"path": "city-of-albany-patio-rules.html", "published": "2026-12-19", "type": "Council guide", "icon": "pin",
            "card": "City of Albany patio rules: when you need approval, deck engineering and what to check first.",
            "title": "City of Albany Patio Rules (2026)",
            "desc": "City of Albany patio, pergola and deck rules: development approval and building permits, decks over 1 m, replacing old patios, Water Corporation approval and checklists.",
            "eyebrow": "Council guide", "h1": "City of Albany patio rules", "crumb": "Albany patio rules",
            "answer": "<p>In the City of Albany, a patio, pergola or deck may need development approval, a building permit or both, depending on its size, height and location. Decks more than <strong>1 m</strong> above ground need engineering certification.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/deck-height-rules", "Deck height rules"), ("/patio-plans-for-council", "Patio plans for council"), ("/pergola-vs-patio", "Pergola vs patio")],
            "sources": [("Patios & Decks, City of Albany", "https://www.albany.wa.gov.au/develop-build-do-business/building-structures/patios-decks.aspx")]}
