BODY = """
<h2>When you need your neighbour's consent</h2>
<p>Part 6 of WA's Building Act 2011 covers building work that affects the land next door. You need each neighbouring owner's consent, or a court order, before your work:</p>
<ul>
<li><strong>Encroaches:</strong> any part of the building sits over the boundary, such as footings, eaves or gutters (section 76).</li>
<li><strong>Adversely affects</strong> their land, for example digging near the boundary that could undermine their footings, or retaining that changes their ground (section 77).</li>
<li>Needs a <strong>protection structure</strong> on their land, such as temporary shoring (section 78).</li>
<li>Affects a <strong>party wall, a solid dividing fence or a boundary retaining wall</strong> that protects their land (section 79).</li>
<li>Needs <strong>access</strong> to their land to do the work or a survey (section 81).</li>
</ul>
<p>Each of sections 76 to 79 carries a fine of up to <strong>$25,000</strong> if you go ahead without consent or an order.</p>

<h2>Which form</h2>
<ul>
<li><strong>BA20:</strong> the neighbour's consent to encroachment or to their land being adversely affected.</li>
<li><strong>BA20A:</strong> the notice and consent for protection structures, party walls, removing fences and access.</li>
</ul>
<p>The BA1 and BA2 permit forms ask whether your work will encroach or adversely affect other land. If it will, you lodge the signed BA20 or a court order with your application. See <a href="/which-ba-form">which BA form do I need</a>.</p>

<h2>What the notice should include</h2>
<p>Give each owner of the affected land a notice with your plans showing how their land is affected, and a consent form for them to sign. You can also ask permission for a surveyor to come onto their land. Councils often ask neighbours to sign the plans too.</p>

<h2>If your neighbour says no, or doesn't answer</h2>
<p>You can apply to the <strong>Magistrates Court</strong> for an order under section 86:</p>
<ul>
<li>Any time after they refuse.</li>
<li>If they don't answer or ask for more information within <strong>28 days</strong> of your notice.</li>
<li><strong>14 days</strong> after you give them further information they asked for.</li>
</ul>
<p>The court can allow the encroachment or effect, set conditions, or refuse.</p>

<h2>Common jobs that need a BA20</h2>
<ul>
<li>Patios, carports and sheds built right on the boundary with gutters close to the line. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</li>
<li>Retaining walls and excavation close to the boundary.</li>
<li>Replacing a dividing fence as part of the job.</li>
</ul>
<p>Talk to your neighbour early. A signed consent is quicker and cheaper than a court order. Councils vary in what they ask for, so check their checklist. See <a href="/development-approval-vs-building-permit">development approval vs building permit</a>.</p>
"""

FAQS = [
    ("When do I need a BA20 form in WA?",
     "When your building work will encroach onto, or adversely affect, a neighbour's land. The neighbour signs it to consent."),
    ("What is the fine for encroaching without consent in WA?",
     "Up to $25,000 under sections 76 to 79 of the Building Act 2011."),
    ("What if my neighbour won't sign the BA20?",
     "You can apply to the Magistrates Court for an order, after a refusal or if they don't respond within 28 days."),
    ("What is the difference between BA20 and BA20A?",
     "BA20 covers encroachment and adverse effect. BA20A covers protection structures, party walls, fences and access."),
]


def page(S):
    return {"path": "ba20-neighbour-consent-wa.html", "published": "2027-01-02", "type": "Question answer", "icon": "check",
            "card": "BA20 neighbour consent in WA: when you need it, the $25,000 fine, and what to do if they refuse.",
            "title": "BA20 Neighbour Consent Form WA: When You Need It (2027)",
            "desc": "When you need a BA20 or BA20A neighbour consent in WA under the Building Act 2011: encroachment, adverse effect, party walls and access, the $25,000 fine, 28 day rule and Magistrates Court orders.",
            "eyebrow": "Question answer", "h1": "BA20 neighbour consent in WA", "crumb": "BA20 neighbour consent",
            "answer": "<p>In WA you need your neighbour's signed <strong>BA20</strong> consent, or a Magistrates Court order, if your building work will <strong>encroach</strong> over the boundary or <strong>adversely affect</strong> their land. Going ahead without it can mean a fine of up to <strong>$25,000</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/which-ba-form", "Which BA form do I need?"), ("/ba1-vs-ba2", "BA1 vs BA2"), ("/development-approval-vs-building-permit", "Development approval vs building permit")],
            "sources": [("Building Act 2011 (WA), Part 6", "https://www.legislation.wa.gov.au/legislation/prod/filestore.nsf/FileURL/mrdoc_43943.pdf/$FILE/Building%20Act%202011%20-%20%5B01-h0-00%5D.pdf?OpenElement")]}
