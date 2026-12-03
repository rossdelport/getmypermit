BODY = """
<h2>Do you need a permit?</h2>
<p>The City of Nedlands uses the state rules (Building Regulations 2012, Schedule 4) to decide whether work needs a building permit. As an example, the City says a kitchen renovation that doesn't affect the structure may not need one. New pools always do. If you're unsure, the City asks you to send a Building Services enquiry. For common exemptions, see <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>
<p>Even when no building permit is needed, you may still need planning (development) approval or a "deemed to comply" check from the City's planning team.</p>

<h2>Two ways to apply</h2>
<table>
<tr><th>Application</th><th>Who it suits</th><th>City's time limit</th></tr>
<tr><td>Certified (BA1)</td><td>Any building. A private building surveyor signs the Certificate of Design Compliance (BA3) first.</td><td>10 working days</td></tr>
<tr><td>Uncertified (BA2)</td><td>Houses and Class 10 structures only (sheds, patios, carports, pools). The City's surveyor signs the BA3.</td><td>25 working days</td></tr>
</table>
<p>Each type has its own City checklist, and the City says to supply every document up front to avoid delays. You lodge through the City's online enquiry form. More on choosing in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Already built without approval?</h2>
<p>For houses, sheds, patios and other Class 1 and 10 work, you apply for a building approval certificate (BA13). It must come with a Certificate of Building Compliance (BA18) signed by a private certifier. See <a href="/building-without-a-permit-wa">building without a permit</a>.</p>

<h2>Demolition</h2>
<ul>
<li>A demolition permit (BA5) is needed for most demolition, including most partial demolition.</li>
<li>Sheds, patios and carports under <strong>40 m²</strong> are usually exempt, unless they contain asbestos.</li>
<li>Every application needs a rodent baiting certificate. Nedlands only allows <strong>first generation</strong> rat baits.</li>
<li>The City issues a complete demolition permit within <strong>10 working days</strong>.</li>
</ul>

<h2>Verge permits and changes</h2>
<p>If you store materials, park a crane or pump concrete from the verge or road, you need a Permit to Use the Verge and/or Thoroughfare. Without one, the City can stop work, remove items or issue fines. To change approved plans or the builder, lodge a BA19. When work is done, return the BA7 notice of completion within <strong>7 days</strong>.</p>
"""

FAQS = [
    ("How long does a building permit take in Nedlands?",
     "Up to 10 working days for a certified BA1 application, or 25 working days for an uncertified BA2."),
    ("Do I need a permit to demolish a shed in Nedlands?",
     "Usually not if it's a shed, patio or carport under 40 m² with no asbestos. Most other demolition needs a permit."),
    ("What if I built without a permit in Nedlands?",
     "Apply for a building approval certificate (BA13) with a Certificate of Building Compliance (BA18) from a private certifier."),
    ("Do I need a verge permit in Nedlands?",
     "Yes, if you use the verge or road for materials, cranes, trucks or concrete pumps during building work."),
]


def page(S):
    return {"path": "city-of-nedlands-building-permits.html", "published": "2026-12-04", "type": "Council guide", "icon": "pin",
            "card": "City of Nedlands building permits: BA1 vs BA2 timeframes, retrospective approval, demolition rules, rat baiting and verge permits.",
            "title": "City of Nedlands Building Permits (2026)",
            "desc": "City of Nedlands building permit guide: certified 10-day vs uncertified 25-day applications, BA13 for unapproved work, demolition under 40 m², rat baiting rules and verge permits.",
            "eyebrow": "Council guide", "h1": "City of Nedlands building permits", "crumb": "Nedlands building permits",
            "answer": "<p>In the City of Nedlands you can lodge a certified (BA1) application, decided within <strong>10 working days</strong>, or an uncertified (BA2) one for houses and sheds, decided within <strong>25 working days</strong>. Small sheds, patios and carports under 40 m² can usually be demolished without a permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/building-without-a-permit-wa", "Building without a permit"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit")],
            "sources": [("Do I need a permit?, City of Nedlands", "https://www.nedlands.wa.gov.au/development/building/do-i-need-a-permit.aspx"),
                        ("Applying for a permit, City of Nedlands", "https://www.nedlands.wa.gov.au/development/building/applying-for-a-permit.aspx")]}
