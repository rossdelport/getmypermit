BODY = """
<h2>Do sheds need a permit in Fremantle?</h2>
<p>The City of Fremantle says Class 10a work, which includes sheds, patios and carports, needs a building permit. Under WA's building rules, a small freestanding shed of <strong>10 m² or less</strong> and no more than <strong>2.4 m</strong> high is usually exempt. Anything bigger, attached or taller needs a permit. Check yours with the <a href="/shed-size-checker">shed size checker</a>, or read <a href="/what-is-a-class-10a-building">what is a Class 10a building</a>.</p>

<h2>Planning approval is separate</h2>
<p>Fremantle has many heritage areas, and the City's planning rules (including Local Planning Policy 1.7 on exemptions) decide whether a shed also needs development approval. It's a separate step from the building permit and is usually decided within 60 days, or 90 days if advertised. Councils vary, so ask the duty planner (weekdays 10am to 3pm) before you buy.</p>

<h2>Which form to use</h2>
<table>
<tr><th>Application</th><th>City's time limit</th></tr>
<tr><td>Certified (BA1), with a Certificate of Design Compliance from a private surveyor</td><td>10 business days</td></tr>
<tr><td>Uncertified (BA2), where the City checks the plans</td><td>25 business days</td></tr>
</table>
<p>For sheds and other Class 10 work, the owner doesn't need to sign the BA1 or BA2 form.</p>

<h2>What to send</h2>
<p>The City has a separate checklist for Class 10a buildings. Expect to need a site plan with setbacks, elevations and structural details. Our <a href="/shed-permit-checklist">shed permit checklist</a> covers the usual items.</p>

<h2>After approval</h2>
<ul>
<li>The permit usually lasts 2 years. Use a BA22 form to extend it.</li>
<li>A verge bond or obstruction permit may apply if you use the verge.</li>
<li>Lodge a BA7 notice of completion within 7 days of finishing.</li>
</ul>
<p>Built a shed without a permit? Fremantle has an unauthorised works checklist. Contact building@fremantle.wa.gov.au or 1300 693 736.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Fremantle?",
     "Usually, unless it's freestanding, 10 m² or less and no more than 2.4 m high."),
    ("How long does a shed permit take in Fremantle?",
     "Up to 10 business days for a certified BA1, or 25 business days for an uncertified BA2."),
    ("Do I need planning approval for a shed in Fremantle?",
     "Sometimes, especially in heritage areas. It's a separate step, usually decided within 60 days."),
    ("Does the owner have to sign a shed permit form in Fremantle?",
     "No. For Class 10 work like sheds, the owner's signature isn't required."),
]


def page(S):
    return {"path": "city-of-fremantle-shed-rules.html", "published": "2026-12-08", "type": "Council guide", "icon": "pin",
            "card": "City of Fremantle shed rules: when a shed needs a permit, planning in heritage areas, BA1 vs BA2 timeframes and what to send.",
            "title": "City of Fremantle Shed Rules (2026)",
            "desc": "City of Fremantle shed rules: building permit requirements for Class 10a sheds, the usual 10 m² exemption, planning approval and heritage, BA1 vs BA2 timeframes and after approval.",
            "eyebrow": "Council guide", "h1": "City of Fremantle shed rules", "crumb": "Fremantle shed rules",
            "answer": "<p>In the City of Fremantle, sheds are Class 10a buildings and usually need a building permit, unless freestanding, <strong>10 m² or less</strong> and up to <strong>2.4 m</strong> high. A BA1 is decided within 10 business days and a BA2 within 25. Heritage areas may also need planning approval.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/what-is-a-class-10a-building", "What is a Class 10a building")],
            "sources": [("Information for building approvals, City of Fremantle", "https://www.fremantle.wa.gov.au/planning-and-building/planning-and-building-applications/building/information-for-building-approvals/"),
                        ("Planning FAQs, City of Fremantle", "https://www.fremantle.wa.gov.au/planning-and-building/planning-and-building-applications/planning/planning-faqs/")]}
