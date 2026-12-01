BODY = """
<h2>Patio or pergola?</h2>
<p>The Shire of Coolgardie uses these meanings:</p>
<ul>
<li><strong>Patio:</strong> open on two or more sides, with a waterproof roof. It can be attached to the house or not.</li>
<li><strong>Pergola or shade sail:</strong> an open frame with a roof that lets water through, or no roof.</li>
</ul>
<p>More in <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When a patio doesn't need planning approval</h2>
<p>A patio usually doesn't need development approval if it meets <strong>all</strong> of these:</p>
<ul>
<li>No more than <strong>2.7 m</strong> high.</li>
<li>No more than <strong>10 m</strong> long.</li>
<li>The roof or gutter is at least <strong>450 mm</strong> from the side or rear boundary.</li>
<li>It meets the street setback, generally <strong>3 m</strong> in residential areas.</li>
<li>You keep enough open space and uncovered outdoor living area, generally <strong>50%</strong> in residential areas.</li>
</ul>
<p>Pergolas and shade sails usually don't need planning approval at all. Building near the side? See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</p>

<h2>When you need a building permit</h2>
<ul>
<li><strong>Patio:</strong> no permit only if it's freestanding, <strong>10 m²</strong> or less and <strong>2.4 m</strong> high or lower.</li>
<li><strong>Pergola or shade sail:</strong> no permit only if it's freestanding, <strong>20 m²</strong> or less and <strong>2.4 m</strong> high or lower.</li>
</ul>
<p>Anything else needs a building permit. So any patio attached to the house needs one.</p>

<h2>Two examples from the Shire</h2>
<ul>
<li>A 7 m long, 2.5 m high patio of 20 m², roof 0.5 m off the side boundary, on an R30 lot with over 50 m² of open garden left: <strong>no planning approval, but a building permit</strong>.</li>
<li>The same kind of patio at <strong>2.9 m</strong> high: it's over the 2.7 m limit, so it needs <strong>both</strong> planning approval and a building permit.</li>
</ul>

<h2>Do I need my neighbour's OK?</h2>
<p>No, not if your patio meets the exemptions, and not to lodge a planning application. But the Shire may ask neighbours for comment if it thinks they could be affected.</p>

<h2>Timeframes</h2>
<p>The Shire has <strong>60 days</strong> to decide a planning application, though it says patios are usually quicker.</p>

<h2>What to lodge</h2>
<ul>
<li><strong>Planning:</strong> application form signed by every owner, checklist, fee, floor plan (1:100), site plan (1:100 or 1:200) and elevations (1:100), plus a letter explaining anything that doesn't meet the R-Codes.</li>
<li><strong>Building permit:</strong> a BA1 with a Certificate of Design Compliance, or a BA2 with the Shire's uncertified checklist, plus the fee.</li>
</ul>
<p>Get your drawings right with <a href="/patio-plans-for-council">patio plans for council</a>.</p>

<h2>Contact</h2>
<p>Shire of Coolgardie Development Services: 9080 2111, planning@coolgardie.wa.gov.au.</p>
"""

FAQS = [
    ("Do I need planning approval for a patio in Coolgardie?",
     "Usually not if it's no more than 2.7 m high and 10 m long, the roof is at least 450 mm from side and rear boundaries, and you meet the street setback and open space rules."),
    ("Do I need a building permit for a patio in Coolgardie?",
     "Yes, unless it's freestanding, 10 m² or less and no more than 2.4 m high."),
    ("Does a pergola need approval in Coolgardie?",
     "Pergolas and shade sails usually don't need planning approval. They don't need a building permit if freestanding, 20 m² or less and 2.4 m high or lower."),
    ("How long does a patio planning application take in Coolgardie?",
     "The Shire has 60 days, but says patio applications are usually faster."),
]


def page(S):
    return {"path": "shire-of-coolgardie-patio-rules.html", "published": "2026-12-02", "type": "Council guide", "icon": "pin",
            "card": "Shire of Coolgardie patio rules: the 2.7 m and 10 m planning limits, when you need a building permit, worked examples and what to lodge.",
            "title": "Shire of Coolgardie Patio Rules (2026)",
            "desc": "Shire of Coolgardie patio, pergola and shade sail rules: no planning approval up to 2.7 m high and 10 m long, 450 mm boundary setback, building permit triggers, examples and lodgement checklist.",
            "eyebrow": "Council guide", "h1": "Shire of Coolgardie patio rules", "crumb": "Coolgardie patio rules",
            "answer": "<p>In the Shire of Coolgardie, a patio usually doesn't need planning approval if it's no more than <strong>2.7 m high</strong> and <strong>10 m long</strong>, with the roof at least <strong>450 mm</strong> from the side and rear boundaries. You still need a <strong>building permit</strong> unless it's freestanding, 10 m² or less and 2.4 m high or lower.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/patio-on-boundary-wa", "Patios on the boundary"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Fact sheet: Patios, pergolas and shade sails (Rev 1, Feb 2024), Shire of Coolgardie", "https://www.coolgardie.wa.gov.au/documents/12633/factsheet-patios-pergolas-and-shade-sails")]}
