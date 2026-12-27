BODY = """
<h2>Do you need a building permit in Esperance?</h2>
<p>For most building work, yes. The Shire of Esperance issues building permits for houses, sheds, carports, patios, pools and other structures. Some minor work is exempt under the Building Regulations 2012. If you're not sure, the Shire will give you a written answer if you send its Exempt Building Work Request form with plans. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Get these approvals first</h2>
<p>The Shire won't accept a building permit application until:</p>
<ul>
<li><strong>Development (planning) approval</strong> has been issued, if your project needs it.</li>
<li><strong>Septic approval</strong> (apparatus for the treatment of sewage) has been issued, if needed.</li>
</ul>
<p>An incomplete application, or one missing these approvals, can be refused and the fee kept.</p>

<h2>Certified or uncertified</h2>
<ul>
<li><strong>BA1 (certified):</strong> a private building surveyor certifies the design first. All commercial buildings (Class 2 to 9) must go this way. The Shire decides in <strong>10 business days</strong>.</li>
<li><strong>BA2 (uncertified):</strong> for houses, sheds, garages, pools, fences and retaining walls (Class 1 and 10). The Shire certifies the design and decides in <strong>25 business days</strong>.</li>
</ul>
<p>The clock starts the day after a complete application arrives. If the Shire asks for more information, you have <strong>21 days</strong> to send it or the application may be refused. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to lodge</h2>
<ul>
<li>Email your application and PDFs to the Shire's building team. Everything is processed online.</li>
<li>Use the Shire's checklist for your project (new homes, sheds and patios, pools, decks and retaining walls, relocated buildings, re-roofing or demolition).</li>
<li>Changing an approved permit needs a new application listing every change and its value.</li>
<li>If your work affects a neighbour's land, such as a wall on the boundary, you'll need a BA20 form signed by them.</li>
</ul>

<h2>Demolition</h2>
<p>A demolition permit is needed before you knock down a house, garage or carport, unless the work is exempt. A WorkSafe-licensed contractor is needed for all demolition except single storey houses. See <a href="/demolition-permit-wa">demolition permits in WA</a>.</p>

<p>Building Services: (08) 9071 0676, Windich Street, Esperance. Councils vary, so check your lot before you start.</p>
"""

FAQS = [
    ("How long does a building permit take in Esperance?",
     "10 business days for a certified application or 25 business days for an uncertified one, from the day after it is complete."),
    ("Do I need planning approval before a building permit in Esperance?",
     "If your project needs it, yes. The Shire won't accept the building application until planning and septic approvals are issued."),
    ("How do I lodge a building permit in Esperance?",
     "Email the application and PDF plans to the Shire's Building Services team."),
    ("How do I check if my work is exempt in Esperance?",
     "Send the Shire's Exempt Building Work Request form with detailed plans for a written answer."),
]


def page(S):
    return {"path": "shire-of-esperance-building-permits.html", "published": "2026-12-28", "type": "Council guide", "icon": "pin",
            "card": "Shire of Esperance building permits: approvals first, BA1 vs BA2, timeframes and lodging.",
            "title": "Shire of Esperance Building Permits (2026)",
            "desc": "How building permits work in the Shire of Esperance: planning and septic approval first, BA1 10 days vs BA2 25 days, the 21 day rule, lodging by email, exemptions and demolition.",
            "eyebrow": "Council guide", "h1": "Shire of Esperance building permits", "crumb": "Esperance building permits",
            "answer": "<p>In the Shire of Esperance, most building work needs a <strong>building permit</strong>. Planning and septic approvals must be issued first. The Shire decides certified (BA1) applications in <strong>10 business days</strong> and uncertified (BA2) in <strong>25</strong>. Lodge by email.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/demolition-permit-wa", "Demolition permits in WA")],
            "sources": [("Applications for Building Approvals, Shire of Esperance", "https://www.esperance.wa.gov.au/develop/building/applications-for-building-approvals.aspx")]}
