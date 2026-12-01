BODY = """
<h2>What needs a building permit in Cambridge</h2>
<p>The Town of Cambridge says you need a permit for any structural building work, or where you change how a space is used. You must have the permit <strong>before</strong> work starts. The Town's list includes:</p>
<ul>
<li>New houses, and renovations or additions with structural changes.</li>
<li>Converting spaces, like a garage into an office or a store room into an ensuite.</li>
<li>Site work to prepare for building, like changing ground levels.</li>
<li>Carports, patios, pergolas, louvred roofs, sheds and garages.</li>
<li>Front fences and retaining walls.</li>
<li>Swimming pools and spas.</li>
</ul>
<p>Not sure? See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>, or call the Town's Building Services team on 9347 6000.</p>

<h2>Check planning first</h2>
<p>Some projects need development approval before the building permit. The Town has a <strong>Deemed-to-Comply check</strong>: its planners look at your plans and tell you if you need development approval or can go straight to a building permit. The Town lists this check at <strong>$100</strong> for minor work and <strong>$295</strong> for major work.</p>

<h2>Certified or uncertified</h2>
<ul>
<li><strong>Certified (BA1):</strong> a private building surveyor checks your plans first and gives you a Certificate of Design Compliance. The Town must decide within <strong>10 business days</strong> of you paying the fees. The Town strongly recommends this for new houses and major additions.</li>
<li><strong>Uncertified (BA2):</strong> the Town's building surveyor certifies the plans. It takes up to <strong>25 business days</strong> from payment. Suits smaller projects.</li>
</ul>
<p>Compare them in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to lodge</h2>
<p>Email your application to the Town at mail@cambridge.wa.gov.au (up to 50 MB per email, or send a Dropbox or WeTransfer link). The Town does a pre-lodgement check, then contacts you to pay.</p>
<p>If the work is over $20,000, you pay the Construction Training Fund levy directly and include the receipt. The Town also holds a <strong>works bond</strong> on developments over $20,000 to cover any damage to roads, footpaths or street trees. You can ask for it back at the end with your BA7 notice of completion.</p>

<h2>Built without a permit?</h2>
<p>Apply for a <strong>Building Approval Certificate</strong>. It must include a Certificate of Building Compliance from an independent building surveyor. Learn more in <a href="/certificate-of-building-compliance">certificate of building compliance</a>.</p>

<h2>Demolition</h2>
<p>You need a demolition permit to pull down all or part of a building. Sheds, patios and other Class 10 structures of <strong>40 m² or less</strong> don't need one.</p>

<h2>Changing approved plans</h2>
<p>The Town says changes to plans that already have development approval often need an application to amend that approval, even if the change would normally be exempt. Check with the Town before you change anything.</p>
"""

FAQS = [
    ("How long does a building permit take in the Town of Cambridge?",
     "Certified (BA1) applications within 10 business days and uncertified (BA2) within 25 business days, counted from when you pay the fees."),
    ("How do I lodge a building permit in Cambridge?",
     "By email to mail@cambridge.wa.gov.au. The Town does a pre-lodgement check and then contacts you for payment."),
    ("Do I need a permit to demolish a shed in Cambridge?",
     "Not if it's a Class 10 structure like a shed or patio with a floor area of 40 m² or less."),
    ("What if I built without a permit in Cambridge?",
     "Apply for a Building Approval Certificate, with a Certificate of Building Compliance from an independent building surveyor."),
]


def page(S):
    return {"path": "town-of-cambridge-building-permits.html", "published": "2026-12-02", "type": "Council guide", "icon": "pin",
            "card": "Town of Cambridge building permits: what needs one, the planning check, 10 and 25 day time limits, lodging by email and works bonds.",
            "title": "Town of Cambridge Building Permits (2026)",
            "desc": "Town of Cambridge building permit guide: what needs a permit, the Deemed-to-Comply planning check, BA1 10 days and BA2 25 days, email lodgement, works bonds, demolition and unapproved work.",
            "eyebrow": "Council guide", "h1": "Town of Cambridge building permits", "crumb": "Cambridge building permits",
            "answer": "<p>In the Town of Cambridge you need a building permit for any structural work, including carports, patios, sheds, pools and front fences. Lodge by email. Certified (BA1) applications are decided within <strong>10 business days</strong> and uncertified (BA2) within <strong>25 business days</strong> of paying the fees.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/certificate-of-building-compliance", "Certificate of building compliance")],
            "sources": [("Building approvals and permits, Town of Cambridge", "https://www.cambridge.wa.gov.au/Plan-Build/Building/Building-Approvals-Permits")]}
