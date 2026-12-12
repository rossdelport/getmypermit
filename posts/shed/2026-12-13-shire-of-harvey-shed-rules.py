BODY = """
<h2>When a shed needs a building permit</h2>
<p>The Shire of Harvey's information sheet (updated July 2026) says a shed or outbuilding needs a building permit if it is <strong>bigger than 10 m²</strong> or <strong>taller than 2.4 m</strong>. Garages, workshops and sea containers count as outbuildings too. Check yours with our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Planning approval</h2>
<p>In <strong>residential zones</strong>, a shed doesn't need development approval if it meets the deemed-to-comply rules of the R-Codes. In every other zone, ask the Shire's planning team. Size and height limits depend on the zone:</p>
<table>
<tr><th>Zone</th><th>Size and height</th><th>Setbacks</th></tr>
<tr><td>Residential</td><td>See the local planning policy</td><td>Not in the front yard; side and rear per R-Codes Table 2a</td></tr>
<tr><td>Rural Residential</td><td>See the local planning policy</td><td>20 m front and rear, 10 m sides</td></tr>
<tr><td>Rural and Priority Agriculture</td><td>No specific limits</td><td>20 m from all boundaries</td></tr>
</table>
<p>Want to build closer than that? You'll need a development application approved before the building permit is assessed. More in <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Bushfire areas</h2>
<ul>
<li>A shed more than <strong>6 m</strong> from the house doesn't need to meet bushfire building standards.</li>
<li>Within 6 m of a house built <strong>after April 2016</strong>, it must meet the property's BAL rating.</li>
<li>Near an older house, the Shire looks at it case by case.</li>
</ul>

<h2>Owner-builders and timeframes</h2>
<p>You can build your own shed. If the work is worth more than <strong>$50,000</strong>, you need an owner-builder certificate (or a registered builder) before the permit can be issued. The Shire processes a BA1 in 10 working days and a BA2 in 25, once everything is lodged. Use our <a href="/shed-permit-checklist">shed permit checklist</a> to get it right first time.</p>
"""

FAQS = [
    ("How big can a shed be in Harvey without a permit?",
     "Up to 10 m² and no taller than 2.4 m. Anything bigger or taller needs a building permit."),
    ("What are the shed setbacks on rural land in Harvey?",
     "20 m from all boundaries in Rural and Priority Agriculture zones, and 20 m front and rear with 10 m sides in Rural Residential."),
    ("Does my Harvey shed need to meet bushfire rules?",
     "Only if it's within 6 m of a house built after April 2016. Near older houses, the Shire decides case by case."),
    ("Can I build my own shed in Harvey?",
     "Yes. If the work is over $50,000, you need an owner-builder certificate before the permit can be issued."),
]


def page(S):
    return {"path": "shire-of-harvey-shed-rules.html", "published": "2026-12-13", "type": "Council guide", "icon": "pin",
            "card": "Shire of Harvey shed rules: the 10 m² and 2.4 m trigger, rural setbacks, bushfire rules and owner-builders.",
            "title": "Shire of Harvey Shed Rules (2026)",
            "desc": "Shire of Harvey shed rules: when a shed needs a building permit, planning by zone, 20 m rural setbacks, bushfire rules, the $50,000 owner-builder limit and timeframes.",
            "eyebrow": "Council guide", "h1": "Shire of Harvey shed rules", "crumb": "Harvey shed rules",
            "answer": "<p>In the Shire of Harvey, a shed needs a building permit if it's over <strong>10 m²</strong> or taller than <strong>2.4 m</strong>. On rural land, sheds must usually sit 20 m from boundaries. Owner-builders need a certificate for work over $50,000.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/rural-shed-approval", "Rural shed approval"), ("/shed-permit-checklist", "Shed permit checklist")],
            "sources": [("Building Information Sheet: Outbuildings & Sheds (July 2026), Shire of Harvey", "https://www.harvey.wa.gov.au/wp-content/uploads/2026/07/Sheds-and-Outbuildings.pdf")]}
