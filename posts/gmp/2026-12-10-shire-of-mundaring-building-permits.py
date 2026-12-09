BODY = """
<h2>What doesn't need a building permit in Mundaring</h2>
<p>The Shire of Mundaring lists these common jobs as exempt under the Building Regulations 2012:</p>
<ul>
<li><strong>Sheds and patios</strong> that are freestanding, under <strong>10 m²</strong> and under <strong>2.4 m</strong> high. If you have more than one, the 10 m² counts all of them together.</li>
<li><strong>Pergolas</strong> (open, pervious roof) under 2.4 m high and under 20 m² in total.</li>
<li><strong>Retaining walls</strong> holding back no more than 0.5 m of soil, not tied to other building work.</li>
<li><strong>Rainwater tanks</strong> of 5,000 litres or less, and solar panels on a house or shed roof.</li>
<li>Like-for-like repairs that don't touch the structure or change floor area or height.</li>
</ul>
<p>Exempt work still has to meet building standards, and planning approval may still be needed. Councils vary, so check before you build. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Forms: BA1 or BA2</h2>
<p>The forms are on the WA Government website. A certified application (BA1) also needs a Certificate of Design Compliance (BA3) from a private building surveyor. The legal decision time is usually 10 business days for a BA1 and 25 for a BA2. Not sure which? Read <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Shire fees</h2>
<table>
<tr><th>Item</th><th>Amount</th></tr>
<tr><td>Minimum permit fee</td><td>$121</td></tr>
<tr><td>Permit fee, houses and outbuildings</td><td>0.32% of the estimated cost</td></tr>
<tr><td>Building Services Levy, work up to $45,000</td><td>$61.65</td></tr>
<tr><td>Building Services Levy, work over $45,000</td><td>0.137% of the value</td></tr>
<tr><td>Retrospective approval levy, up to $45,000</td><td>$123.30 flat</td></tr>
<tr><td>Retrospective approval levy, over $45,000</td><td>0.274% of the value</td></tr>
</table>
<p>The Shire says the Construction Training Fund levy only applies when the work is over $100,000. It also has a fee calculator spreadsheet on its website.</p>

<h2>How to lodge</h2>
<p>Email your application to shire@mundaring.wa.gov.au, drop it at the Shire office, or post it to 7000 Great Eastern Highway, Mundaring WA 6073. Building Services is on (08) 9290 6660. When the work is done, lodge a <a href="/ba7-notice-of-completion">BA7 notice of completion</a> within 7 days.</p>
"""

FAQS = [
    ("Do I need a building permit for a small shed in Mundaring?",
     "Not if it's freestanding, under 10 m² and under 2.4 m high. All small sheds and patios on the lot count together toward the 10 m²."),
    ("How much is a building permit in the Shire of Mundaring?",
     "The Shire charges 0.32% of the estimated cost for houses and outbuildings, with a $121 minimum, plus the Building Services Levy."),
    ("How do I lodge a building permit in Mundaring?",
     "Email it to shire@mundaring.wa.gov.au, hand it in at the Shire office, or post it to 7000 Great Eastern Highway, Mundaring."),
    ("Does unapproved building work cost more to fix in Mundaring?",
     "Yes. The levy for a retrospective approval is $123.30 for work up to $45,000, or 0.274% above that, double the normal rate."),
]


def page(S):
    return {"path": "shire-of-mundaring-building-permits.html", "published": "2026-12-10", "type": "Council guide", "icon": "pin",
            "card": "Shire of Mundaring building permits: what's exempt, BA1 or BA2, the 0.32% fee and $121 minimum, and how to lodge.",
            "title": "Shire of Mundaring Building Permits (2026)",
            "desc": "Shire of Mundaring building permits: what work is exempt, BA1 vs BA2, the 0.32% fee and $121 minimum, Building Services Levy, retrospective approvals and how to lodge.",
            "eyebrow": "Council guide", "h1": "Shire of Mundaring building permits", "crumb": "Mundaring building permits",
            "answer": "<p>In the Shire of Mundaring, most building work needs a permit, but small freestanding sheds and patios (under <strong>10 m²</strong> and 2.4 m high) are exempt. The Shire's fee is <strong>0.32%</strong> of the estimated cost, with a $121 minimum, plus the Building Services Levy.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/ba7-notice-of-completion", "BA7 notice of completion"), ("/owner-builder-checker", "Owner-builder checker")],
            "sources": [("Do I need a building permit?, Shire of Mundaring", "https://www.mundaring.wa.gov.au/plan-build/understanding-regulations-approvals-and-permits/do-i-need-a-building-permit.aspx"),
                        ("Building permit applications, Shire of Mundaring", "https://www.mundaring.wa.gov.au/plan-build/building-and-planning-applications/building-permit-applications.aspx")]}
