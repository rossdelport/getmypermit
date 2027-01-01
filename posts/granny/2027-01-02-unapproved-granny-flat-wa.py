BODY = """
<h2>Is your granny flat approved?</h2>
<p>A granny flat needs a building permit in WA, and sometimes planning approval too. If there's no record of approval, it's <strong>unauthorised work</strong>. This often comes up when you buy a house with a converted garage or an old backyard unit. Ask the council for a plan search to see what's on record. See <a href="/granny-flat-building-permit">granny flat building permits</a>.</p>

<h2>What can happen</h2>
<ul>
<li>Building without a required permit is an offence under section 9 of the Building Act 2011. The maximum fine is <strong>$50,000</strong> for a first offence, rising to $100,000 and 12 months' jail for a third.</li>
<li>The council can issue a <strong>building order</strong> (section 110) requiring you to stop work, fix the building or <strong>remove it</strong>, or to keep it unoccupied.</li>
<li>Renting out an unapproved granny flat can cause problems with insurance and with buyers later.</li>
</ul>

<h2>How to make it legal</h2>
<ol>
<li><strong>Check planning.</strong> If the granny flat doesn't meet the R-Codes (for example it's over 70 m&sup2; or too close to a boundary), you may need retrospective development approval first. State planning fees for retrospective approval add a penalty of <strong>twice the normal fee</strong>. See <a href="/granny-flat-planning-approval">granny flat planning approval</a>.</li>
<li><strong>Get a BA18 certificate of building compliance.</strong> A registered building surveyor inspects the granny flat and certifies it substantially complies with the building standards, with plans showing how.</li>
<li><strong>Lodge a BA13</strong> application for a building approval certificate (section 51) with the council. The state fee is <strong>0.38% of the value</strong> of the work (minimum $121), plus the building services levy.</li>
</ol>
<p>A council can't issue a building permit after the event. The BA13 is the way to approve work already built.</p>

<h2>What if it doesn't comply?</h2>
<p>The surveyor can't certify work that doesn't meet the standards. Common problems are fire separation near boundaries, wet area waterproofing, smoke alarms, energy efficiency and missing engineering. You may need to fix these first, and the surveyor may ask for an engineer's certificate.</p>

<h2>Old "family only" approvals</h2>
<p>Some older granny flats were approved only for family members. In some councils that condition can be removed. See our <a href="/rent-out-granny-flat-wa">guide to renting out a granny flat</a>. Councils vary, so ask yours before you spend money on fixes.</p>
"""

FAQS = [
    ("What happens if my granny flat isn't approved in WA?",
     "It's unauthorised work. The council can order it fixed or removed, and fines of up to $50,000 apply for a first offence."),
    ("How do I get an unapproved granny flat approved in WA?",
     "Get any planning approval needed, then a BA18 from a building surveyor, then lodge a BA13 with the council."),
    ("How much does retrospective approval for a granny flat cost?",
     "The BA13 fee is 0.38% of the value of the work (minimum $121) plus the levy, plus surveyor costs. Retrospective planning approval adds twice the normal fee."),
    ("Can a council issue a building permit after it's built?",
     "No. Work already built is approved with a BA13 building approval certificate instead."),
]


def page(S):
    return {"path": "unapproved-granny-flat-wa.html", "published": "2027-01-02", "type": "Question answer", "icon": "check",
            "card": "Unapproved granny flat in WA: the risks, fines, and how to get it approved with a BA13.",
            "title": "Unapproved Granny Flat WA: Risks and How to Fix It (2027)",
            "desc": "What to do about an unapproved granny flat in WA: Building Act fines, building orders, retrospective planning approval, BA18 certificate and BA13 building approval certificate fees.",
            "eyebrow": "Question answer", "h1": "Unapproved granny flat in WA", "crumb": "Unapproved granny flat",
            "answer": "<p>An unapproved granny flat in WA is <strong>unauthorised work</strong>. The council can order it fixed or removed, and fines can reach <strong>$50,000</strong>. To make it legal, get any planning approval needed, a <strong>BA18</strong> from a building surveyor, then lodge a <strong>BA13</strong> with the council.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-building-permit", "Granny flat building permits"), ("/granny-flat-planning-approval", "Granny flat planning approval"), ("/rent-out-granny-flat-wa", "Rent out a granny flat")],
            "sources": [("Building Act 2011 (WA), sections 9, 51 and 110", "https://www.legislation.wa.gov.au/legislation/prod/filestore.nsf/FileURL/mrdoc_43943.pdf/$FILE/Building%20Act%202011%20-%20%5B01-h0-00%5D.pdf?OpenElement"),
                        ("Building approvals fees, Building and Energy WA", "https://www.wa.gov.au/organisation/building-and-energy/building-approvals")]}
