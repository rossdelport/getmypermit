BODY = """
<h2>Planning approval and a building permit</h2>
<p>The Town of Mosman Park says you need both development (planning) approval and a building permit before starting work, unless the work is exempt. Planning is controlled by Local Planning Scheme No. 3, the R-Codes and the Town's local policies.</p>
<p>The Town lists these as examples that need planning approval:</p>
<ul>
<li>A new house, grouped dwellings or apartments.</li>
<li>Extending or altering a building, including sheds, patios, garages, carports and solar panels.</li>
<li>Replacing a structure, such as pulling down an old patio and building a new one.</li>
<li>Changing how the property is used, signs, or running a business from home.</li>
</ul>
<p>Work that meets an exemption and all its conditions doesn't need planning approval. Where planning approval is needed, the building permit can't be applied for until it's granted.</p>

<h2>How long it takes</h2>
<table>
<tr><th>Application</th><th>Town's time limit</th></tr>
<tr><td>Planning, not advertised</td><td>60 calendar days</td></tr>
<tr><td>Planning, advertised to neighbours</td><td>90 days</td></tr>
<tr><td>Certified building permit (BA1)</td><td>10 business days</td></tr>
<tr><td>Uncertified building permit (BA2)</td><td>25 business days</td></tr>
</table>
<p>If the Town asks for more information, you have up to <strong>21 calendar days</strong> to send it or the application may be refused. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Small structures that may not need a building permit</h2>
<ul>
<li><strong>Freestanding patio, carport or shade sail:</strong> 10 m² or less and no more than 2.4 m high.</li>
<li><strong>Pergola with a house:</strong> 20 m² or less and no more than 2.4 m high.</li>
</ul>
<p>Neither exemption applies in wind region C or D. More in <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>What to send</h2>
<p>Apply by email to admin@mosmanpark.wa.gov.au using the Town's forms and checklists. For patios, carports and shade sails, the Town says plans must be certified by a structural engineer, whichever form you use.</p>

<h2>Extra costs for bigger jobs</h2>
<ul>
<li>Work over $20,000 needs an <strong>infrastructure protection bond</strong> to cover verge damage.</li>
<li>Using the verge for skips, materials or cranes needs a Permit for Activity on Thoroughfare.</li>
<li>If your planning approval asks for a construction management plan, it must be approved before you lodge the building permit, or the permit goes on hold.</li>
</ul>

<h2>Owner-builders and finishing up</h2>
<p>For work over $20,000 you need an owner-builder certificate before the Town will issue a permit. When the work is done, lodge a BA7 notice of completion. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</p>
"""

FAQS = [
    ("How long does a building permit take in Mosman Park?",
     "Up to 10 business days for a certified BA1, or 25 business days for an uncertified BA2."),
    ("Do I need planning approval for a patio in Mosman Park?",
     "Often. The Town lists sheds, patios, garages and carports as examples that need planning approval unless an exemption applies."),
    ("How do I lodge a building application in Mosman Park?",
     "By email to admin@mosmanpark.wa.gov.au, using the Town's forms and checklists."),
    ("Is there a bond for building work in Mosman Park?",
     "Yes. Work over $20,000 needs an infrastructure protection bond for verge damage."),
]


def page(S):
    return {"path": "town-of-mosman-park-building-permits.html", "published": "2026-12-07", "type": "Council guide", "icon": "pin",
            "card": "Town of Mosman Park building permits: planning vs building approval, 10 and 25 day timeframes, small structure exemptions and bonds.",
            "title": "Town of Mosman Park Building Permits (2026)",
            "desc": "Town of Mosman Park building permit guide: when planning approval is needed, BA1 vs BA2 timeframes, 60 and 90 day planning times, small structure exemptions, bonds and owner-builders.",
            "eyebrow": "Council guide", "h1": "Town of Mosman Park building permits", "crumb": "Mosman Park building permits",
            "answer": "<p>In the Town of Mosman Park, most work needs planning approval and a building permit unless exempt. A certified BA1 is decided within <strong>10 business days</strong> and an uncertified BA2 within <strong>25</strong>. Planning takes up to 60 days, or 90 if advertised.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Approvals and timeframes, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/do-i-need-approval/"),
                        ("Carports, patio, pergola and shade sails, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/building-a-patio-pergola-or-shade-sail/")]}
