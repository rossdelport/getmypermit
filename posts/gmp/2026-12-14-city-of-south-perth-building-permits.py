BODY = """
<h2>What needs a building permit in South Perth?</h2>
<p>The City of South Perth says a permit is needed for any building work that involves building a structure, alterations or extensions, or changing ground levels. Its list includes:</p>
<ul>
<li>New homes, additions and alterations.</li>
<li>Carports, sheds, garages and workshops.</li>
<li>Decks, patios, verandahs, gazebos and pergolas.</li>
<li>Swimming pools and spas.</li>
<li>Rainwater tanks.</li>
<li>Front fences and retaining walls.</li>
<li>Commercial buildings, fit-outs and refurbishments.</li>
</ul>
<p>The permit must be issued <strong>before</strong> any work starts. A few small structures are exempt under the state rules. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>. If you're unsure, the City's Building Services team is on 9474 0777.</p>

<h2>Planning approval may come first</h2>
<p>The City says development approval is needed for most building work, or when you change how a site is used. Depending on the project, you may need both planning approval and a building permit. Sort out planning first, because a building permit can't usually be issued while planning approval is still outstanding.</p>

<h2>How to apply</h2>
<p>Applications are lodged online through the City's mySouthPerth portal. You can apply in one of two ways:</p>
<ul>
<li><strong>Certified (BA1):</strong> a private building surveyor checks your plans first and issues a certificate of design compliance.</li>
<li><strong>Uncertified (BA2):</strong> the City checks your plans itself. This is common for homeowners doing sheds, patios and carports.</li>
</ul>
<p>Not sure which? Read <a href="/ba1-vs-ba2">BA1 vs BA2</a>. Under WA law a council usually has 10 business days to decide a certified application and 25 business days for an uncertified one.</p>

<h2>Other permits the City issues</h2>
<ul>
<li><strong>Demolition permits</strong> for pulling down or removing any building or structure. See <a href="/demolition-permit-wa">demolition permits in WA</a>.</li>
<li><strong>Occupancy permits</strong> for some building classes. All development approval conditions must be cleared with Planning first, with a clearance letter.</li>
<li><strong>Road reserve bonds</strong>, which you can claim back once work is finished.</li>
</ul>

<h2>Getting old plans</h2>
<p>Property owners can ask the City for copies of the plans tied to past building permits through a document archive search. Commercial search fees apply to unit complexes of five or more units, and to businesses run from a home. Fees for building approvals are in the City's fees and charges schedule.</p>
"""

FAQS = [
    ("Do I need a building permit in South Perth?",
     "For most work, yes. The City needs a permit for new structures, alterations, extensions and changes to ground levels, including sheds, patios, carports, pools and front fences."),
    ("How do I apply for a building permit in South Perth?",
     "Online through the City's mySouthPerth portal, as a certified (BA1) or uncertified (BA2) application."),
    ("Do I need planning approval too?",
     "Often. The City says development approval is needed for most building work, so check with Planning before you lodge."),
    ("How do I contact South Perth building services?",
     "Call the City on 9474 0777."),
]


def page(S):
    return {"path": "city-of-south-perth-building-permits.html", "published": "2026-12-14", "type": "Council guide", "icon": "pin",
            "card": "City of South Perth building permits: what needs one, planning first, BA1 vs BA2 and how to lodge online.",
            "title": "City of South Perth Building Permits (2026)",
            "desc": "City of South Perth building permits: what work needs a permit, when planning approval comes first, BA1 vs BA2, demolition and occupancy permits, and how to lodge online.",
            "eyebrow": "Council guide", "h1": "City of South Perth building permits", "crumb": "South Perth building permits",
            "answer": "<p>In the City of South Perth, you need a building permit <strong>before</strong> you build, alter, extend or change ground levels. That covers sheds, patios, carports, decks, pools, rainwater tanks, front fences and retaining walls. Lodge online through mySouthPerth.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/demolition-permit-wa", "Demolition permits in WA")],
            "sources": [("Building Approvals, City of South Perth", "https://southperth.wa.gov.au/development/building/building-approvals"),
                        ("Development Applications, City of South Perth", "https://cosp.t1cloud.com/apps/KnowledgeBase/mySouthPerth/article/Lodge_a_Development_Application")]}
