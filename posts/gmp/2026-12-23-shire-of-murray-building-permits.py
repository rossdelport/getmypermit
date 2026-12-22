BODY = """
<h2>Do you need a building permit in Murray?</h2>
<p>The Shire of Murray (Pinjarra, Ravenswood, Yunderup and nearby) says a building permit is generally needed for building work, with some exceptions. The Shire keeps a list of buildings that don't need one. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Certified or uncertified</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> for homes (Class 1) and sheds, patios and pools (Class 10). The Shire's own building surveyor checks the plans. Decided within <strong>25 working days</strong>.</li>
<li><strong>Certified (BA1):</strong> a private building surveyor issues the Certificate of Design Compliance first. Decided within <strong>10 working days</strong>. Shops, offices and other commercial buildings must go this way.</li>
</ul>
<p>If the Shire needs more information, the clock waits until you send it. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Planning approval</h2>
<p>In residential areas, many projects don't need a development application. That includes a single house, extensions like patios, carports, pools, garages and verandahs, granny flats, and sheds, as long as they meet the rules. You do need one in a flood prone or heritage area, or if you want to vary a standard.</p>

<h2>Fees and builders</h2>
<p>Building fees are based on the value of the work, with a minimum Shire fee of <strong>$121</strong> plus a <strong>$61.65</strong> Building Services Levy. Sheds, patios and pergolas worth over $50,000 must be built by a registered builder or an approved owner-builder. See the <a href="/owner-builder-checker">owner-builder checker</a>.</p>

<h2>How to lodge</h2>
<p>Lodge in person at 1915 Pinjarra Road, Pinjarra, by post, or by email to mailbag@murray.wa.gov.au. The Shire contacts you to arrange payment for emailed applications.</p>

<h2>When you finish</h2>
<p>A notice of completion, plus any inspection or test certificates, must reach the Shire within <strong>7 days</strong> of finishing.</p>

<h2>Demolition</h2>
<p>A demolition permit is needed to pull down or remove a building, with some exceptions. You'll need proof the building has been baited for rodents and that service providers were told.</p>
<p>Councils vary, so check your lot before you start.</p>
"""

FAQS = [
    ("Do I need a building permit in the Shire of Murray?",
     "Generally yes for building work. Some small structures are exempt under state rules."),
    ("How long does a building permit take in Murray?",
     "10 working days for a certified application and 25 working days for an uncertified one."),
    ("What is the minimum building permit fee in Murray?",
     "A minimum Shire fee of $121 plus a $61.65 Building Services Levy. Fees rise with the value of the work."),
    ("Do I need planning approval for a patio or shed in Murray?",
     "Usually not in residential areas if it meets the rules. Flood prone or heritage areas, or variations, need a development application."),
]


def page(S):
    return {"path": "shire-of-murray-building-permits.html", "published": "2026-12-23", "type": "Council guide", "icon": "pin",
            "card": "Shire of Murray building permits: BA1 vs BA2, 10 or 25 working days, fees, planning and lodging.",
            "title": "Shire of Murray Building Permits (2026)",
            "desc": "How building permits work in the Shire of Murray (Pinjarra): certified vs uncertified, 10 or 25 working days, minimum fees, when planning approval is needed and how to lodge.",
            "eyebrow": "Council guide", "h1": "Shire of Murray building permits", "crumb": "Murray building permits",
            "answer": "<p>In the Shire of Murray, most building work needs a <strong>building permit</strong>. The Shire decides certified (BA1) applications in <strong>10 working days</strong> and uncertified (BA2) in <strong>25</strong>. Fees start at $121 plus a $61.65 levy.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/owner-builder-checker", "Owner-builder checker")],
            "sources": [("Building Permit, Shire of Murray", "https://www.murray.wa.gov.au/plan-and-build/building-applications/permits/building-permit.aspx"),
                        ("Development Applications, Shire of Murray", "https://www.murray.wa.gov.au/plan-and-build/planning-applications/development-applications.aspx"),
                        ("Demolition Permit, Shire of Murray", "https://www.murray.wa.gov.au/plan-and-build/building-applications/permits/demolition-permit.aspx")]}
