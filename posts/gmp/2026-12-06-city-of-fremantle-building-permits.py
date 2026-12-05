BODY = """
<h2>Which form to use</h2>
<table>
<tr><th>Application</th><th>Used for</th><th>City's time limit</th></tr>
<tr><td>Certified (BA1)</td><td>Any building. Required for Class 1b and Class 2 to 9 buildings. You get a Certificate of Design Compliance from a private building surveyor first.</td><td>10 business days</td></tr>
<tr><td>Uncertified (BA2)</td><td>Houses (Class 1a) and Class 10 structures such as sheds, patios, carports and pools.</td><td>25 business days</td></tr>
</table>
<p>For houses and Class 10 work, the owner's signature is not needed on a BA1 or BA2 form. Not sure which one fits? Read <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Checklists the City publishes</h2>
<p>The City of Fremantle has separate checklists for:</p>
<ul>
<li>Class 10a buildings (sheds, garages, carports, patios)</li>
<li>Class 10b structures (fences, walls, masts)</li>
<li>New houses and additions (Class 1a)</li>
<li>Swimming pools and spas</li>
<li>Unauthorised work (Class 1, 2 to 9 and 10)</li>
<li>Demolition</li>
</ul>
<p>Use the right checklist, as missing documents are the most common reason for delays.</p>

<h2>Planning approval is a separate step</h2>
<p>A building permit only covers how the building is built. If your project needs planning (development) approval, you'll need that first. Planning decisions usually take up to <strong>60 days</strong>, or <strong>90 days</strong> if the application is advertised to neighbours. Advertising runs for at least 14 days. A duty planner is available on weekdays from 10am to 3pm to answer questions before you apply.</p>

<h2>After the permit</h2>
<ul>
<li>A building permit is valid for <strong>2 years</strong>. If you need longer, apply for an extension with a BA22 form before it runs out.</li>
<li>Work on or near the verge may need a verge bond or an obstruction permit.</li>
<li>For pools, the City inspects the safety barrier.</li>
<li>When work is finished, lodge a BA7 notice of completion within <strong>7 days</strong>, with any inspection certificates. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</li>
</ul>

<h2>Built without a permit?</h2>
<p>Fremantle has a checklist for unauthorised work. You'll usually need a certificate of building compliance from a private building surveyor. Read <a href="/building-without-a-permit-wa">building without a permit in WA</a>.</p>

<h2>Contact</h2>
<p>Email building@fremantle.wa.gov.au or call 1300 693 736.</p>
"""

FAQS = [
    ("How long does a building permit take in Fremantle?",
     "The City has up to 10 business days for a certified BA1 application and 25 business days for an uncertified BA2."),
    ("Does the owner need to sign a building permit form in Fremantle?",
     "Not for houses or Class 10 structures like sheds and patios, whether you lodge a BA1 or a BA2."),
    ("How long is a Fremantle building permit valid?",
     "Usually 2 years. You can ask for more time with a BA22 extension form."),
    ("Do I need planning approval as well?",
     "Sometimes. It's a separate step, usually decided within 60 days, or 90 days if advertised."),
]


def page(S):
    return {"path": "city-of-fremantle-building-permits.html", "published": "2026-12-06", "type": "Council guide", "icon": "pin",
            "card": "City of Fremantle building permits: BA1 vs BA2, 10 and 25 day timeframes, checklists, planning approval and what happens after.",
            "title": "City of Fremantle Building Permits (2026)",
            "desc": "City of Fremantle building permit guide: BA1 vs BA2, 10 vs 25 business day timeframes, the City's checklists, planning approval timeframes, permit validity, BA22 extensions and BA7.",
            "eyebrow": "Council guide", "h1": "City of Fremantle building permits", "crumb": "Fremantle building permits",
            "answer": "<p>In the City of Fremantle, a certified (BA1) building permit is decided within <strong>10 business days</strong> and an uncertified (BA2) within <strong>25</strong>. Permits usually last 2 years, and you lodge a BA7 within 7 days of finishing.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/ba7-notice-of-completion", "BA7 notice of completion"), ("/building-without-a-permit-wa", "Building without a permit in WA")],
            "sources": [("Information for building approvals, City of Fremantle", "https://www.fremantle.wa.gov.au/planning-and-building/planning-and-building-applications/building/information-for-building-approvals/")]}
