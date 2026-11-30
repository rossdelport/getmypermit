BODY = """
<h2>What the Shire calls a deck</h2>
<p>The Shire of Mundaring describes a deck as a framed structure with a flat surface that can take weight. It's usually outdoors, raised off the ground and joined to the house.</p>

<h2>Keep it 900 mm off the boundary</h2>
<p>The Shire says the National Construction Code needs <strong>every deck</strong>, whatever its height or size, to be at least <strong>900 mm</strong> from any boundary for fire separation.</p>

<h2>Height rules</h2>
<ul>
<li>A deck more than <strong>0.5 m</strong> above natural ground and less than <strong>7.5 m</strong> from a neighbour's boundary needs <strong>planning approval</strong>, or privacy screening that meets the R-Codes visual privacy rules.</li>
<li>A deck more than <strong>1 m</strong> high needs a balustrade that meets the building code.</li>
</ul>
<p>More on heights in <a href="/deck-height-rules">deck height rules in WA</a>.</p>

<h2>How it must be built</h2>
<ul>
<li><strong>Timber frame:</strong> designed and built to AS 1684.2-2010. The building surveyor may ask for engineer's details.</li>
<li><strong>Steel frame:</strong> designed and certified by a registered structural engineer.</li>
</ul>

<h2>Bushfire areas</h2>
<p>In a bushfire prone area, a deck within <strong>6 m</strong> of the house must be built to AS 3959 if the house was built in 2014 or later, or the deck work costs over $20,000.</p>

<h2>Getting your building permit</h2>
<ol>
<li><strong>Apply</strong> with a BA2 (uncertified) form. Include a scaled site plan showing the deck and setbacks, the deck's elevations and heights, and structural certification.</li>
<li><strong>Assessment:</strong> the Shire says permits are usually assessed and approved within <strong>10 business days</strong>. Permits are posted to the builder.</li>
<li><strong>Finish:</strong> lodge a BA7 notice of completion when the deck is done.</li>
</ol>
<p>The Shire has a building fee calculator on its website. For a rough idea of total costs, see <a href="/deck-permit-cost">deck permit cost</a>.</p>

<h2>Adding a roof?</h2>
<p>A roof over the deck turns it into a patio or pergola question too. See <a href="/roof-on-pergola-approval">roof on a pergola approval</a>.</p>

<h2>Contact</h2>
<p>Shire of Mundaring Building Services: (08) 9290 6660, shire@mundaring.wa.gov.au.</p>
"""

FAQS = [
    ("How close to the boundary can a deck be in Mundaring?",
     "The Shire says every deck must be at least 900 mm from any boundary for fire separation, whatever its size or height."),
    ("When does a deck need planning approval in Mundaring?",
     "When it's more than 0.5 m above natural ground and less than 7.5 m from a neighbour's boundary, unless you add privacy screening that meets the R-Codes."),
    ("Does a deck need a balustrade in Mundaring?",
     "Yes, once it's more than 1 m high."),
    ("How long does a deck permit take in Mundaring?",
     "The Shire says building permits are usually assessed and approved within 10 business days."),
]


def page(S):
    return {"path": "shire-of-mundaring-deck-rules.html", "published": "2026-12-01", "type": "Council guide", "icon": "pin",
            "card": "Shire of Mundaring deck rules: 900 mm from boundaries, the 0.5 m privacy trigger, balustrades over 1 m, bushfire rules and the permit steps.",
            "title": "Shire of Mundaring Deck Rules (2026)",
            "desc": "Shire of Mundaring deck rules: 900 mm boundary setback, planning approval or screening above 0.5 m, balustrades over 1 m, timber and steel frame rules, bushfire areas and building permit steps.",
            "eyebrow": "Council guide", "h1": "Shire of Mundaring deck rules", "crumb": "Mundaring deck rules",
            "answer": "<p>In the Shire of Mundaring, every deck needs to be at least <strong>900 mm</strong> from any boundary. A deck more than <strong>0.5 m</strong> high and within 7.5 m of a neighbour needs <strong>planning approval or privacy screening</strong>. You lodge a building permit, which the Shire usually approves within <strong>10 business days</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/deck-height-rules", "Deck height rules"), ("/deck-permit-cost", "Deck permit cost"), ("/roof-on-pergola-approval", "Roof on a pergola approval")],
            "sources": [("Decks, Shire of Mundaring", "https://www.mundaring.wa.gov.au/plan-build/building-and-renovating-structures/decks.aspx")]}
