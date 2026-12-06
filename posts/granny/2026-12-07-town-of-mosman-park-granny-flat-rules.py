BODY = """
<h2>Planning approval, building approval, or both</h2>
<p>The Town of Mosman Park says a granny flat (ancillary dwelling) may need development (planning) approval, a building permit, or both. Under WA's state rules, a granny flat usually doesn't need planning approval if it meets all the R-Codes "deemed-to-comply" requirements, including being <strong>70 m² or less</strong> and meeting the setbacks. Mosman Park has heritage places and its own Local Planning Scheme No. 3, so check early. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>
<p>If planning approval is needed, the Town has <strong>60 days</strong> to decide (90 if advertised), and you can't lodge the building permit until it's granted.</p>

<h2>The building permit</h2>
<ul>
<li>A building permit is always needed before you start.</li>
<li>Certified BA1: decided within <strong>10 working days</strong>. Uncertified BA2: <strong>25 working days</strong>.</li>
<li>Whichever form you use, the Town says you need an engineer to certify your plans.</li>
<li>If the Town asks for more information, you have up to 21 calendar days to send it.</li>
<li>Lodge by email to admin@mosmanpark.wa.gov.au using the Town's forms and checklists.</li>
</ul>

<h2>Fees, bonds and levies</h2>
<p>For a dwelling worth over $20,000, the Town lists the building application fee as <strong>0.19%</strong> and the Building Services Levy as <strong>0.137%</strong> of the contract price. You'll also usually pay:</p>
<ul>
<li>an <strong>infrastructure protection bond</strong> for verge damage,</li>
<li>the <strong>CTF levy</strong> (0.2%) on bigger jobs, and</li>
<li>a Permit for Activity on Thoroughfare if skips, materials or cranes go on the verge.</li>
</ul>

<h2>Other things to check</h2>
<ul>
<li>A construction management plan, if your planning approval asks for one. It must be approved before you lodge the building permit.</li>
<li>Water Corporation and Western Power assets, like sewer easements and power poles.</li>
<li>Noisy work only 7am to 7pm Monday to Saturday, never Sundays or public holidays.</li>
<li>Owner-builders need a certificate for work over $20,000 before the permit is issued.</li>
<li>Consent from neighbours if the work could affect their land.</li>
</ul>
<p>Plan your size and parking with the <a href="/granny-flat-size-calculator">granny flat size calculator</a> and <a href="/granny-flat-parking">granny flat parking</a>.</p>
"""

FAQS = [
    ("Do I need planning approval for a granny flat in Mosman Park?",
     "Not always. Under WA rules, a granny flat of 70 m² or less that meets all deemed-to-comply rules usually doesn't. Heritage places may differ."),
    ("How long does a granny flat permit take in Mosman Park?",
     "Up to 10 working days for a certified BA1, or 25 working days for an uncertified BA2."),
    ("What are the Mosman Park building fees for a granny flat?",
     "For work over $20,000, 0.19% of the contract price plus the 0.137% Building Services Levy, and usually a bond and CTF levy."),
    ("How do I lodge a granny flat application in Mosman Park?",
     "By email to admin@mosmanpark.wa.gov.au with the Town's forms and checklists."),
]


def page(S):
    return {"path": "town-of-mosman-park-granny-flat-rules.html", "published": "2026-12-07", "type": "Council guide", "icon": "pin",
            "card": "Town of Mosman Park granny flat rules: planning vs building approval, 10 and 25 day timeframes, fees, bonds and what to check.",
            "title": "Town of Mosman Park Granny Flat Rules (2026)",
            "desc": "Town of Mosman Park granny flat rules: when planning approval is needed, BA1 vs BA2 timeframes, building fees and levies, the infrastructure bond, owner-builders and noise hours.",
            "eyebrow": "Council guide", "h1": "Town of Mosman Park granny flat rules", "crumb": "Mosman Park granny flats",
            "answer": "<p>In the Town of Mosman Park, a granny flat always needs a building permit, decided within <strong>10 working days</strong> (BA1) or <strong>25</strong> (BA2). Planning approval is usually only needed if it's over 70 m² or doesn't meet the R-Codes.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-size-calculator", "Granny flat size calculator"), ("/granny-flat-parking", "Granny flat parking")],
            "sources": [("Building a granny flat, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/building-a-granny-flat-ancillary-dwelling/"),
                        ("Approvals and timeframes, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/do-i-need-approval/"),
                        ("Ancillary dwelling information sheet, WA Planning", "https://www.planning.wa.gov.au/docs/default-source/planning-reform/pr-info-sheet-granny-flat.pdf")]}
