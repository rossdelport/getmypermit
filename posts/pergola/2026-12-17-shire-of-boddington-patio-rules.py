BODY = """
<h2>What is a patio in Boddington?</h2>
<p>The Shire of Boddington defines a patio as an open structure, enclosed on no more than 2 sides, with a waterproof roof. It can be freestanding or attached to the house, in metal or timber.</p>

<h2>Height and setbacks</h2>
<ul>
<li>Posts up to <strong>2.4 m</strong> high.</li>
<li>Roof up to <strong>2.7 m</strong> for a flat roof, or <strong>4.2 m</strong> for a gable roof.</li>
<li>In residential zones, posts can usually go up to the boundary, with the roof and gutters at least <strong>0.5 m</strong> back.</li>
<li>On a corner lot, keep at least <strong>1.5 m</strong> from the side street boundary, unless you apply to vary the R-Codes.</li>
</ul>
<p>More on boundaries in <a href="/patio-on-boundary-wa">patio on the boundary in WA</a>.</p>

<h2>Do you need a building permit?</h2>
<p>A pergola or shade sail up to <strong>20 m²</strong> and up to <strong>2.4 m</strong> high doesn't need one. A roofed patio usually does. See <a href="/roof-on-pergola-approval">roof on a pergola</a>. The Shire also says planning approval may be needed, so check with Planning on 9883 4999.</p>

<h2>What to lodge</h2>
<ul>
<li>BA2 form (uncertified), or BA1 with a certificate of design compliance.</li>
<li>Site plan at 1:200 with levels, setbacks, septic (if any) and north point.</li>
<li>Floor plan and elevations at 1:100.</li>
<li>Cross sections and building specifications.</li>
<li>Engineer's details if a deck is over 500 mm above ground.</li>
</ul>
<p>Need drawings? See <a href="/patio-plans-for-council">patio plans for council</a>.</p>

<h2>Timeframes</h2>
<ul>
<li><strong>BA2:</strong> up to 25 business days.</li>
<li><strong>BA1:</strong> up to 10 business days.</li>
<li>If asked for more information, you usually have 21 days to reply.</li>
<li>A permit is generally valid for 2 years. The builder lodges a BA7 within 7 days of finishing.</li>
</ul>
"""

FAQS = [
    ("Do I need a permit for a patio in Boddington?",
     "Usually yes for a roofed patio. A pergola or shade sail up to 20 m² and 2.4 m high doesn't need a building permit."),
    ("How high can a patio be in Boddington?",
     "Posts up to 2.4 m, a flat roof up to 2.7 m and a gable roof up to 4.2 m."),
    ("Can a patio go on the boundary in Boddington?",
     "In residential zones, posts usually can, with the roof and gutters at least 0.5 m from the boundary."),
    ("How long does a Boddington patio permit take?",
     "Up to 25 business days for an uncertified (BA2) application, or 10 for a certified (BA1) one."),
]


def page(S):
    return {"path": "shire-of-boddington-patio-rules.html", "published": "2026-12-17", "type": "Council guide", "icon": "pin",
            "card": "Shire of Boddington patio rules: heights, boundary setbacks, permits and what to lodge.",
            "title": "Shire of Boddington Patio Rules (2026)",
            "desc": "Shire of Boddington patio rules: post and roof heights, 0.5 m boundary gap, corner lot setbacks, when you need a building permit, the plans to lodge and timeframes.",
            "eyebrow": "Council guide", "h1": "Shire of Boddington patio rules", "crumb": "Boddington patio rules",
            "answer": "<p>In the Shire of Boddington, patio posts can be up to <strong>2.4 m</strong> high, with a flat roof up to <strong>2.7 m</strong> or a gable up to <strong>4.2 m</strong>. Posts can usually reach the boundary, with the roof and gutters <strong>0.5 m</strong> back. Most roofed patios need a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/patio-on-boundary-wa", "Patio on the boundary in WA"), ("/roof-on-pergola-approval", "Roof on a pergola"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Information Sheet and Checklist: Patio, Shire of Boddington", "https://www.boddington.wa.gov.au/documents/22696/information-sheet-and-checklist-patio")]}
