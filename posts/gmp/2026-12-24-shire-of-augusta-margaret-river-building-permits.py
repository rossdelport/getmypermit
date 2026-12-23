BODY = """
<h2>Do you need a building permit in Augusta Margaret River?</h2>
<p>The Shire of Augusta Margaret River says a building permit is needed for all structures, including new works, alterations, additions, pools, spas, pool fences, patios, retaining walls and sheds. A few small jobs are exempt under the Building Regulations 2012. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Sort these out first</h2>
<ul>
<li><strong>Planning approval</strong>, if your project needs it, must be granted before you apply.</li>
<li><strong>Effluent disposal approval</strong> (septic), if needed, must also come first. That matters on the many unsewered lots in the Shire.</li>
<li><strong>Owner-builder approval</strong> is needed if you're building it yourself and the work is worth over $20,000. Lodge it with your application. See the <a href="/owner-builder-checker">owner-builder checker</a>.</li>
</ul>

<h2>Certified or uncertified</h2>
<ul>
<li><strong>Certified (BA1):</strong> a private building surveyor issues a Certificate of Design Compliance (BA3) first. The Shire assesses in <strong>10 business days</strong>. Commercial buildings must go this way.</li>
<li><strong>Uncertified (BA2):</strong> only for houses (Class 1a) and sheds, patios and other Class 10 buildings. The Shire assesses in <strong>25 business days</strong>.</li>
</ul>
<p>Public holidays don't count. If the Shire asks for more information, you have <strong>21 calendar days</strong> to send it, or the application can be refused and the fee kept. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to apply</h2>
<ol>
<li>Check the Shire's check sheet for your project type (house, shed, patio, unauthorised works or demolition).</li>
<li>Fill in the BA1 or BA2 form from the state Building and Energy website.</li>
<li>Add your builder's registration or owner-builder approval.</li>
<li>Lodge through the Shire's online Building Services Application form. Paper copies are accepted at the front counter.</li>
<li>Pay the fees when the Shire emails you.</li>
</ol>

<h2>When you finish</h2>
<p>Lodge a BA7 Notice of Completion within <strong>7 days</strong>. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</p>
<p>Building Services: 08 9780 5255. Councils vary, so check your lot before you start.</p>
"""

FAQS = [
    ("Do I need a building permit in Augusta Margaret River?",
     "Yes for most structures, including sheds, patios, pools and retaining walls. A few small jobs are exempt."),
    ("How long does a building permit take in Margaret River?",
     "10 business days for a certified application or 25 business days for an uncertified one."),
    ("Do I need planning approval before a building permit in Margaret River?",
     "If your project needs planning approval, it must be granted before you apply for the building permit."),
    ("What if I miss the 21 day deadline for more information?",
     "The Shire can refuse the application and keep the fee."),
]


def page(S):
    return {"path": "shire-of-augusta-margaret-river-building-permits.html", "published": "2026-12-24", "type": "Council guide", "icon": "pin",
            "card": "Shire of Augusta Margaret River building permits: BA1 vs BA2, timeframes, approvals first and BA7.",
            "title": "Augusta Margaret River Building Permits (2026)",
            "desc": "How building permits work in the Shire of Augusta Margaret River: what needs one, planning and septic approval first, 10 or 25 business days, 21 day rule and how to apply.",
            "eyebrow": "Council guide", "h1": "Shire of Augusta Margaret River building permits", "crumb": "Margaret River building permits",
            "answer": "<p>In the Shire of Augusta Margaret River, a <strong>building permit</strong> is needed for most structures. Get any planning or septic approval first. The Shire assesses certified (BA1) applications in <strong>10 business days</strong> and uncertified (BA2) in <strong>25</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Building Permit Application, Shire of Augusta Margaret River", "https://www.amrshire.wa.gov.au/planning-and-building/building-your-property/building-permit-application")]}
