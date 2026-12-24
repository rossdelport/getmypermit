BODY = """
<h2>Do you need a building permit in Dardanup?</h2>
<p>The Shire of Dardanup says a building permit is needed for most homes, sheds and other structures, including new work, alterations, additions and extensions. A few small jobs are exempt under Schedule 4 of the Building Regulations 2012, such as a freestanding shed or patio of <strong>10 m&sup2; or less</strong> and no more than 2.4 m high. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Planning approval comes first</h2>
<p>Under the Building Act 2011, every other approval, including planning approval, must be in place before you lodge. In Dardanup, planning approval is usually needed for granny flats, grouped dwellings, and anything that goes outside the R-Codes, such as smaller boundary setbacks or an oversized shed.</p>

<h2>Certified or uncertified</h2>
<ul>
<li><strong>BA1 (certified):</strong> a private building surveyor issues the Certificate of Design Compliance (BA3) first. The Shire then decides in <strong>10 business days</strong>.</li>
<li><strong>BA2 (uncertified):</strong> the Shire does both the BA3 and the permit, in <strong>25 business days</strong>.</li>
</ul>
<p>Public holidays don't count. The clock starts only once your application is complete and paid. If the Shire asks for more information, you have <strong>21 calendar days</strong> to send it or the application can be refused. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>What to include</h2>
<ul>
<li>The BA1 or BA2 form, with every owner named.</li>
<li>A site plan at 1:200 showing the street, north point, the size of everything and setbacks to boundaries.</li>
<li>Elevations at 1:100 with wall and ridge heights measured from natural ground level.</li>
<li>Engineering details, a site classification and specifications where needed.</li>
<li>A BAL assessment if you're in a bushfire prone area.</li>
<li>Registered builder details or <a href="/owner-builder-checker">owner-builder approval</a> where needed.</li>
</ul>

<h2>Lodging and fees</h2>
<p>Email a PDF of your application to the Shire (up to 25 MB), drop it at the Eaton or Dardanup office, or post it. The Shire contacts you for payment once your application is confirmed. The minimum building permit fee for work under $20,000 is <strong>$182.65</strong>. Work over $100,000 also needs the BCITF levy (0.2%).</p>

<h2>When you finish</h2>
<p>Lodge a BA7 Notice of Completion. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>. Councils vary, so check your lot before you start.</p>
"""

FAQS = [
    ("Do I need a building permit in Dardanup?",
     "Yes for most structures. Only small jobs such as a freestanding shed or patio of 10 m2 or less and 2.4 m high are exempt."),
    ("How long does a building permit take in Dardanup?",
     "10 business days for a certified application or 25 business days for an uncertified one, once it is complete and paid."),
    ("How much is a building permit in Dardanup?",
     "The minimum building permit fee for work under $20,000 is $182.65. Bigger jobs are on the Shire's fee schedule."),
    ("How do I lodge a building application in Dardanup?",
     "Email a PDF to the Shire, lodge in person at Eaton or Dardanup, or post it."),
]


def page(S):
    return {"path": "shire-of-dardanup-building-permits.html", "published": "2026-12-25", "type": "Council guide", "icon": "pin",
            "card": "Shire of Dardanup building permits: BA1 vs BA2, plans needed, fees, lodging and timeframes.",
            "title": "Shire of Dardanup Building Permits (2026)",
            "desc": "How building permits work in the Shire of Dardanup: what needs one, planning first, BA1 vs BA2 timeframes, the 21 day rule, plans, lodging and the minimum fee.",
            "eyebrow": "Council guide", "h1": "Shire of Dardanup building permits", "crumb": "Dardanup building permits",
            "answer": "<p>In the Shire of Dardanup, most building work needs a <strong>building permit</strong>. Get any planning approval first. The Shire decides certified (BA1) applications in <strong>10 business days</strong> and uncertified (BA2) in <strong>25</strong>. The minimum fee for work under $20,000 is $182.65.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/owner-builder-checker", "Owner-builder checker")],
            "sources": [("Building applications and forms, Shire of Dardanup", "https://www.dardanup.wa.gov.au/development-and-planning/building/building-applications.aspx")]}
