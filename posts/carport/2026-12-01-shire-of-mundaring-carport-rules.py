BODY = """
<h2>Carport, patio or pergola?</h2>
<p>The Shire of Mundaring uses these meanings:</p>
<ul>
<li><strong>Carport:</strong> an open-framed structure with a solid (waterproof) roof, for parking vehicles.</li>
<li><strong>Patio:</strong> an open structure with a solid roof.</li>
<li><strong>Pergola:</strong> an open structure with a see-through roof, or no roof.</li>
</ul>
<p>If it's enclosed on more than two sides, it's no longer a carport. See <a href="/carport-vs-garage">carport vs garage</a>.</p>

<h2>When you don't need a permit</h2>
<p>A carport or patio of <strong>10 m² or less</strong> and no more than <strong>2.4 m</strong> high doesn't need a building permit. Most carports are bigger than that, so most need one. Check yours with <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Setbacks</h2>
<p>Setbacks depend on the structure and your zoning. If your carport doesn't meet them, you need a planning application first. Building close to the side? Read <a href="/carport-on-boundary">carports on the boundary</a>.</p>

<h2>How it must be built</h2>
<ul>
<li><strong>Timber:</strong> to AS 1684.2-2010.</li>
<li><strong>Steel:</strong> certified by a structural engineer.</li>
<li><strong>Bushfire areas:</strong> a carport within 6 m of the house must meet AS 3959 if the house was built in 2014 or later, or the work costs over $20,000.</li>
</ul>

<h2>Getting your building permit</h2>
<ol>
<li><strong>Apply</strong> with a BA2 (uncertified) form. Include:
<ul>
<li>owner details, materials, costs, builder's signature and your contact details</li>
<li>the construction training levy form if the work is over $20,000</li>
<li>a site plan with dimensions, existing buildings, distances to boundaries, and any septic tanks or leach drains</li>
<li>floor plan, elevations, footings, connections, sections and member sizes</li>
<li>engineer's certification, and a BAL report if you're in a bushfire area</li>
</ul></li>
<li><strong>Assessment:</strong> usually within <strong>10 business days</strong>. Permits are posted to the builder.</li>
<li><strong>Finish:</strong> lodge a BA7 notice of completion.</li>
</ol>
<p>Need a site plan? See <a href="/carport-site-plan">how to draw a carport site plan</a>.</p>

<h2>Contact</h2>
<p>Shire of Mundaring Building Services: (08) 9290 6660, shire@mundaring.wa.gov.au.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Mundaring?",
     "Yes, unless it's 10 m² or less and no more than 2.4 m high. Most carports need a building permit."),
    ("What if my carport doesn't meet setbacks in Mundaring?",
     "You need a planning application before the building permit."),
    ("How long does a carport permit take in Mundaring?",
     "The Shire says building permits are usually assessed within 10 business days."),
    ("Does a carport in a bushfire area need special materials?",
     "In Mundaring, if it's within 6 m of the house and the house was built in 2014 or later, or the work costs over $20,000, it must meet AS 3959."),
]


def page(S):
    return {"path": "shire-of-mundaring-carport-rules.html", "published": "2026-12-01", "type": "Council guide", "icon": "pin",
            "card": "Shire of Mundaring carport rules: the 10 m² exemption, setbacks, timber and steel rules, bushfire areas and what goes in your permit.",
            "title": "Shire of Mundaring Carport Rules (2026)",
            "desc": "Shire of Mundaring carport rules: no permit only for 10 m² and 2.4 m high, setback variations need planning, AS 1684 and engineer rules, bushfire areas, BA2 checklist and 10 day assessment.",
            "eyebrow": "Council guide", "h1": "Shire of Mundaring carport rules", "crumb": "Mundaring carport rules",
            "answer": "<p>In the Shire of Mundaring, a carport needs a <strong>building permit</strong> unless it's <strong>10 m² or less and 2.4 m high or lower</strong>. If it doesn't meet setbacks, you need <strong>planning approval</strong> first. The Shire usually assesses building permits within <strong>10 business days</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/carport-on-boundary", "Carports on the boundary"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Carports, patios and pergolas, Shire of Mundaring", "https://www.mundaring.wa.gov.au/plan-build/building-and-renovating-structures/carports-patios-and-pergolas.aspx")]}
