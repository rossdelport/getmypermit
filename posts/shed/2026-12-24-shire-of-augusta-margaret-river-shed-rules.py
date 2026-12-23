BODY = """
<h2>Do you need a building permit for a shed?</h2>
<p>The Shire of Augusta Margaret River says a freestanding shed of <strong>10 m&sup2; or less</strong> and under 2.4 m high doesn't need a building permit. Anything bigger or taller does. See the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Sizes allowed without planning approval</h2>
<p>The Shire's Local Planning Policy 1 sets the sizes that skip planning approval:</p>
<ul>
<li><strong>Residential R15 and above:</strong> 60 m&sup2;, ridge up to 4.2 m (standard R-Codes).</li>
<li><strong>Residential R10:</strong> 75 m&sup2;.</li>
<li><strong>Residential R5 and lower:</strong> 80 m&sup2;.</li>
<li><strong>Rural Residential up to 2 ha:</strong> 120 m&sup2; in total.</li>
<li><strong>Rural Residential over 2 ha, and Environmental Conservation:</strong> 150 m&sup2; in total.</li>
<li><strong>Priority Agriculture:</strong> 150 m&sup2; of sheds, plus up to 450 m&sup2; of farm buildings for a real farming use.</li>
</ul>
<p>On R10 and lower lots, walls can be up to <strong>3.1 m</strong> (or a 3.6 m median height for a skillion roof). On rural residential lots the ridge can be up to <strong>4.5 m</strong>. Lean-tos open on three sides can add up to 25% of the allowed area. Water tanks don't count toward the rural totals.</p>
<p>Above these sizes you'll need planning approval. The policy says sheds well over them (for example over 100 m&sup2; on R10 or 180 m&sup2; on rural lots over 2 ha) are unlikely to be supported.</p>

<h2>Where it can go</h2>
<ul>
<li>Behind the front of the house, and inside the building envelope if there is one.</li>
<li>On R5 lots, the 5 m side setback may not apply if the shed sits wholly behind the house and meets the R-Code setbacks.</li>
</ul>

<h2>House first</h2>
<p>On Residential, Urban Development and Rural Residential land, a shed is only allowed once a house exists or an approved house is being built. The shed's building permit must be issued with or after the house's permit. See <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Other triggers for planning approval</h2>
<p>A shed used as a habitable room, or one in a bushfire prone, heritage or flood area, may need planning approval. Sheds can't be lived in. Get any planning approval before the building permit. Councils vary, so check your zoning. See the <a href="/shed-permit-checklist">shed permit checklist</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Margaret River?",
     "Yes, unless it is freestanding, 10 m2 or less and under 2.4 m high."),
    ("How big can a shed be in Margaret River without planning approval?",
     "60 m2 at R15 and above, 75 m2 at R10, 80 m2 at R5 and lower, 120 m2 on rural residential lots up to 2 ha and 150 m2 over 2 ha."),
    ("Can I build a shed before my house in Margaret River?",
     "No. On residential and rural residential land, a house must exist or be under construction first."),
    ("How high can a shed be in Margaret River?",
     "Walls up to 3.1 m on R10 and lower lots, and a ridge up to 4.5 m on rural residential lots."),
]


def page(S):
    return {"path": "shire-of-augusta-margaret-river-shed-rules.html", "published": "2026-12-24", "type": "Council guide", "icon": "pin",
            "card": "Shire of Augusta Margaret River shed rules: sizes by zone, heights, house-first rule and permits.",
            "title": "Augusta Margaret River Shed Rules (2026)",
            "desc": "Shire of Augusta Margaret River shed rules: building permit threshold, LPP 1 sizes by zone, wall and ridge heights, lean-tos, house-first rule and planning triggers.",
            "eyebrow": "Council guide", "h1": "Shire of Augusta Margaret River shed rules", "crumb": "Margaret River sheds",
            "answer": "<p>In the Shire of Augusta Margaret River, any shed over <strong>10 m&sup2;</strong> or 2.4 m high needs a building permit. Without planning approval you can usually build up to <strong>80 m&sup2;</strong> on R5 lots, or <strong>120 to 150 m&sup2;</strong> on rural residential lots, but only once a house exists or is being built.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("LPP 1 Outbuildings, Farm Buildings and Swimming Pools, Shire of Augusta Margaret River", "https://www.amrshire.wa.gov.au/getmedia/a977de55-dced-4e01-90b4-1dd70f7f2b38/LPP1-Outbuildings-Farming-Buildings-and-Swimming-Pools_2.pdf"),
                        ("Sheds and Outbuildings, Shire of Augusta Margaret River", "https://www.amrshire.wa.gov.au/planning-and-building/building-your-property/sheds-and-outbuildings")]}
