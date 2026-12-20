BODY = """
<h2>Do you need a building permit in Geraldton?</h2>
<p>The City of Greater Geraldton says a building permit is needed before you start most building work. That covers new homes, additions, alterations, changes to ground levels, pools, spas and pool barriers.</p>
<p>Some small jobs are exempt under the Building Regulations 2012. But the City points out that an exemption from a building permit does not exempt you from planning approval. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Certified or uncertified (BA1 or BA2)</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> the City checks your plans against the Building Code and issues the Certificate of Design Compliance. Only for houses (Class 1a) and sheds, garages, patios and carports (Class 10). The City has <strong>25 business days</strong> to decide.</li>
<li><strong>Certified (BA1):</strong> a registered building surveyor checks the plans first and gives you a Certificate of Design Compliance. The City then has <strong>10 business days</strong> to decide.</li>
</ul>
<p>More on the difference: <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Get planning approval first</h2>
<p>The City's checklists say development approval should be sorted before you apply for a building permit. Proof can be a planning approval, a planning assessment or a completed planning assessment sheet.</p>

<h2>What to lodge for a house or addition</h2>
<ul>
<li>BA1 or BA2 form, and all fees when you lodge.</li>
<li>Two full sets of plans drawn to scale: site plan (at least 1:200) with levels, drains, soakwells and driveways.</li>
<li>Owner-builder approval if the work is over $20,000 and you're building it yourself.</li>
<li>Home indemnity insurance if a registered builder does work over $20,000.</li>
<li>Neighbour consent (BA20 or BA20A) if the work affects next door.</li>
<li>Septic approval in unsewered areas, and a crossover permit for a new driveway.</li>
</ul>

<h2>Built without a permit?</h2>
<p>The City says building without a permit is an offence. You may be able to get a Building Approval Certificate after the fact. Without one, you could be told to pull the work down. See <a href="/check-if-building-is-approved">check if a building is approved</a>.</p>

<h2>Other handy facts</h2>
<ul>
<li>The City's own surveyors can do certification work, charged at $210 per hour or as quoted.</li>
<li>A copy of approved building plans costs $80 and needs the owner's signature.</li>
<li>Building Surveying Team: (08) 9956 6916.</li>
</ul>
<p>Councils vary, so check your own lot before you start.</p>
"""

FAQS = [
    ("Do I need a building permit in Geraldton?",
     "Usually yes, for most building work. A few small jobs are exempt, but they may still need planning approval."),
    ("How long does a building permit take in Geraldton?",
     "The City has 10 business days for a certified (BA1) application and 25 business days for an uncertified (BA2) one."),
    ("Can I lodge an uncertified application in Geraldton?",
     "Yes, for houses and Class 10 buildings like sheds, patios and carports. Other building types must be certified."),
    ("What if I built without a permit in Geraldton?",
     "You may be able to apply for a Building Approval Certificate. Without one, the City can require the work to be removed."),
]


def page(S):
    return {"path": "city-of-greater-geraldton-building-permits.html", "published": "2026-12-21", "type": "Council guide", "icon": "pin",
            "card": "City of Greater Geraldton building permits: BA1 vs BA2, timeframes, what to lodge and unapproved work.",
            "title": "City of Greater Geraldton Building Permits (2026)",
            "desc": "How building permits work in the City of Greater Geraldton: certified vs uncertified, 10 or 25 business days, planning approval first, what to lodge and unapproved work.",
            "eyebrow": "Council guide", "h1": "City of Greater Geraldton building permits", "crumb": "Geraldton building permits",
            "answer": "<p>In the City of Greater Geraldton, most building work needs a <strong>building permit</strong> before you start. The City decides certified (BA1) applications in <strong>10 business days</strong> and uncertified (BA2) ones in <strong>25</strong>. Sort planning approval first.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/check-if-building-is-approved", "Check if a building is approved")],
            "sources": [("Building, City of Greater Geraldton", "https://www.cgg.wa.gov.au/build/building/building.aspx"),
                        ("Application requirements, City of Greater Geraldton", "https://www.cgg.wa.gov.au/build/building/application-requirements.aspx"),
                        ("BS10 Residential Dwelling or Addition Information and Checklist, City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/993/bs10-residential-dwelling-or-dwelling-addition-information-and-checklist")]}
