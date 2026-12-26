BODY = """
<h2>Do you need a building permit in Denmark?</h2>
<p>For most building work, yes. The Shire of Denmark is the permit authority for homes, sheds, patios, pools and other structures in the Shire. A few small jobs are exempt under the Building Regulations 2012. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>
<p>The Shire notes that <strong>development (planning) approval may be needed first</strong>, before your building permit can be accepted and issued.</p>

<h2>Which form to use</h2>
<ul>
<li><strong>BA1 (certified):</strong> lodged with a Certificate of Design Compliance from a private building surveyor. It's required for commercial buildings (Class 2 to 9) and optional for houses and sheds.</li>
<li><strong>BA2 (uncertified):</strong> for houses (Class 1a) and sheds, patios and similar (Class 10). The Shire's building surveyor issues both the design certificate and the permit.</li>
<li><strong>BA5:</strong> demolition, full or partial. You must declare any asbestos.</li>
<li><strong>BA13:</strong> a building approval certificate, which can be used to approve unauthorised work after the fact.</li>
</ul>
<p>Under state law the Shire usually decides certified applications within 10 business days and uncertified within 25. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>What to lodge</h2>
<ul>
<li>The right BA form and the Shire's checklist for your building class (1a, 10, or 2 to 9).</li>
<li>Two copies of detailed plans and specifications.</li>
<li>Owner-builder approval from the WA Building Commission if you're building it yourself. See the <a href="/owner-builder-checker">owner-builder checker</a>.</li>
<li>A Department of Health application if you need a septic system or aerobic treatment unit.</li>
</ul>
<p>If your lot is on Water Corporation services, you may also need Water Corporation approval before you build or alter.</p>

<h2>When you finish</h2>
<p>For houses and Class 10 buildings, the builder must lodge a BA7 Notice of Completion within <strong>7 days</strong> of finishing. Commercial buildings need an occupancy permit (BA9) before use. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</p>

<h2>Contact</h2>
<p>Building Services: (08) 9848 0300, 953 South Coast Highway, Denmark. Fees are in the Shire's 2026-27 fees and charges. Councils vary, so check your lot before you start.</p>
"""

FAQS = [
    ("Do I need a building permit in Denmark WA?",
     "Yes for most building work. A few small jobs are exempt under the Building Regulations 2012."),
    ("Do I need planning approval before a building permit in Denmark?",
     "Sometimes. The Shire says development approval may be needed before it can accept your building permit."),
    ("Can I get approval for unauthorised building work in Denmark?",
     "Yes. A BA13 building approval certificate can be used to approve unauthorised work after it is built."),
    ("When is a BA7 due in Denmark?",
     "Within 7 days of finishing work done under a building permit."),
]


def page(S):
    return {"path": "shire-of-denmark-building-permits.html", "published": "2026-12-27", "type": "Council guide", "icon": "pin",
            "card": "Shire of Denmark building permits: BA1 vs BA2, BA13 for unauthorised work, lodging and BA7.",
            "title": "Shire of Denmark Building Permits (2026)",
            "desc": "How building permits work in the Shire of Denmark: BA1, BA2, BA5 and BA13 forms, planning first, what to lodge, Water Corporation and septic approvals, and the BA7.",
            "eyebrow": "Council guide", "h1": "Shire of Denmark building permits", "crumb": "Denmark building permits",
            "answer": "<p>In the Shire of Denmark, most building work needs a <strong>building permit</strong>. Houses and sheds can use a BA2 (the Shire certifies) or a BA1 (a private surveyor certifies). Planning approval may be needed first, and a BA7 is due within 7 days of finishing.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Building Services, Shire of Denmark", "https://www.denmark.wa.gov.au/build-plan-develop/planning-building-services/building-services.aspx")]}
