BODY = """
<h2>What is a deemed-to-comply check?</h2>
<p>In WA, a new single house, or an extension or renovation to one, <strong>doesn't need planning (development) approval</strong> if it meets every "deemed-to-comply" rule in the R-Codes Volume 1 and any local planning policy that changes those rules. That's set out in clause 61 of the state's Deemed Provisions.</p>
<p>The catch is knowing for sure that your plans tick every box. Clause 61A lets you ask your council to check. It's often called a <strong>deemed-to-comply check</strong>. If the council says you're exempt, you can go straight to a building permit.</p>

<h2>Who can use it</h2>
<ul>
<li>Only for <strong>single houses</strong>, and extensions or renovations to existing single houses.</li>
<li>It's <strong>voluntary</strong>. You don't have to ask, but it gives you certainty before you pay for full building drawings.</li>
<li>It doesn't cover other clause 61 exemptions, such as signs or change of use.</li>
</ul>

<h2>What it costs and how long it takes</h2>
<ul>
<li>The fee is a <strong>maximum of $295</strong>, paid when you lodge. For example, the Town of Cottesloe charges $295.</li>
<li>The council must give its advice within <strong>14 days</strong> of accepting a complete application.</li>
</ul>

<h2>What to send</h2>
<ul>
<li>The state's clause 61A application form.</li>
<li>A <strong>site plan</strong> with lot sizes, existing and new structures, existing and proposed ground levels, anything being removed, driveways and paths, car bays and open space and landscaping.</li>
<li><strong>Floor plans</strong> with setbacks to every boundary.</li>
<li><strong>Elevations</strong> with ground levels and wall and roof heights measured from natural ground level.</li>
<li>Optional: your own check against each R-Code rule, which can speed things up.</li>
</ul>
<p>Councils can't accept an incomplete application, and may ask for more before they lodge it. Ask yours which local policies apply. See <a href="/check-if-building-is-approved">how to check if a building is approved</a>.</p>

<h2>What you get back</h2>
<p>The council's advice will say either:</p>
<ul>
<li><strong>Exempt:</strong> lodge your building permit. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</li>
<li><strong>Not exempt:</strong> with a short list of where your plans don't meet the rules.</li>
</ul>
<p>If you're not exempt, you can apply for planning approval, fix your plans and ask again, or fix your plans and go straight to a building permit. Be careful with the last option: if something was missed, the building surveyor may pick it up and send you back for planning approval.</p>

<h2>It's a check, not an approval</h2>
<p>A clause 61A check isn't a development application. There's no neighbour advertising or negotiation. It's a yes or no against the rules. Councils vary in how they handle it, so ask yours first. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>
"""

FAQS = [
    ("What is a deemed-to-comply check in WA?",
     "A clause 61A check where your council confirms whether a single house or extension meets the R-Codes, so it doesn't need planning approval."),
    ("How much does a deemed-to-comply check cost?",
     "Up to $295, paid when you lodge."),
    ("How long does a deemed-to-comply check take?",
     "The council must give advice within 14 days of accepting a complete application."),
    ("Is a deemed-to-comply check required?",
     "No. It's voluntary, but it gives you certainty before you apply for a building permit."),
]


def page(S):
    return {"path": "deemed-to-comply-check-wa.html", "published": "2027-01-01", "type": "Question answer", "icon": "check",
            "card": "Clause 61A deemed-to-comply check: skip planning approval for a single house, $295, 14 days.",
            "title": "Deemed-to-Comply Check WA: Clause 61A Explained (2027)",
            "desc": "How a clause 61A deemed-to-comply check works in WA: who can use it, the $295 maximum fee, 14 day advice, what plans to send, and what to do if your house isn't exempt.",
            "eyebrow": "Question answer", "h1": "Deemed-to-comply check (clause 61A) in WA", "crumb": "Deemed-to-comply check",
            "answer": "<p>A <strong>deemed-to-comply check</strong> (clause 61A) is where your council confirms whether your single house or extension meets the R-Codes, so it needs <strong>no planning approval</strong>. It's voluntary, costs up to <strong>$295</strong>, and councils must reply within <strong>14 days</strong> of a complete application.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/check-if-building-is-approved", "Check if a building is approved")],
            "sources": [("Explanatory Guidelines: Deemed Provisions Clause 61A, WA Planning (via Town of Cottesloe)", "https://www.cottesloe.wa.gov.au/Profiles/cottesloe/Assets/ClientData/Document-Centre/Planning/Explanatory_Guidelines_-_Deemed_Provisions_Clause_61A__1_.pdf"),
                        ("Development Approval Exemptions for Single Houses, Town of Cottesloe", "https://www.cottesloe.wa.gov.au/develop-build/planning/planning-forms-fees-and-checklists/development-approval-exemptions-for-single-houses-clause-61a-deemed-to-comply-check.aspx")]}
