BODY = """
<h2>Do you need a building permit in Capel?</h2>
<p>The Shire of Capel says any new home, addition or structural change to a home needs a building permit. Repairs and small renovations may not, as long as they don't affect how the building holds up. Small sheds and patios (freestanding, 10 m&sup2; or less, up to 2.4 m high) are also exempt. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Certified or uncertified</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> for houses and Class 10 buildings like sheds, patios and decks. The Shire checks your plans and issues the Certificate of Design Compliance. Up to <strong>25 business days</strong>.</li>
<li><strong>Certified (BA1):</strong> a private building surveyor certifies the plans first. Up to <strong>10 business days</strong>.</li>
</ul>
<p>If the Shire asks for more information, you usually get <strong>21 calendar days</strong> to supply it, or the application may be refused. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Other approvals first</h2>
<p>Development approval or health approval (for example a septic system) may be needed before you lodge. Plans also need to go to the Water Corporation, so nothing is built over or too close to their pipes.</p>

<h2>How long a permit lasts</h2>
<p>A building permit is valid for <strong>2 years</strong>. You can apply for one extension of up to 6 months.</p>

<h2>When you finish</h2>
<p>The builder must lodge a BA7 Notice of Completion within <strong>7 days</strong> of finishing. Skipping it can bring a penalty of up to $10,000. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</p>

<h2>Demolition</h2>
<p>You need a demolition permit to knock down all or part of a building. Freestanding sheds and patios of 40 m&sup2; or less may be exempt. Buildings due for demolition must be baited for rodents at least 7 days before.</p>

<h2>Copies of old plans</h2>
<p>Owners can request approved plans: $80 for all plans or $30 for the site plan only, about 10 working days. The Shire doesn't hold a full record of every older building.</p>
<p>Councils vary, so check your lot before you start.</p>
"""

FAQS = [
    ("Do I need a building permit in the Shire of Capel?",
     "Yes for new homes, additions and structural changes. Small repairs and tiny freestanding sheds or patios may be exempt."),
    ("How long does a building permit take in Capel?",
     "Up to 10 business days for a certified application or 25 for an uncertified one."),
    ("How long is a Capel building permit valid?",
     "Two years, with one extension of up to 6 months if you apply and pay the fee."),
    ("What happens after building in Capel?",
     "The builder lodges a BA7 Notice of Completion within 7 days. The penalty for not doing it is up to $10,000."),
]


def page(S):
    return {"path": "shire-of-capel-building-permits.html", "published": "2026-12-22", "type": "Council guide", "icon": "pin",
            "card": "Shire of Capel building permits: BA1 vs BA2, timeframes, 2-year validity, BA7 and demolition.",
            "title": "Shire of Capel Building Permits (2026)",
            "desc": "How building permits work in the Shire of Capel: certified vs uncertified, 10 or 25 business days, 21 days for extra info, 2-year validity, BA7 and demolition permits.",
            "eyebrow": "Council guide", "h1": "Shire of Capel building permits", "crumb": "Capel building permits",
            "answer": "<p>In the Shire of Capel, new homes, additions and structural changes need a <strong>building permit</strong>. The Shire decides certified (BA1) applications in up to <strong>10 business days</strong> and uncertified (BA2) in <strong>25</strong>. Permits last 2 years.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/ba7-notice-of-completion", "BA7 notice of completion"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit")],
            "sources": [("Buildings and Structures, Shire of Capel", "https://www.capel.wa.gov.au/plan-build/building-services/buildings-structures.aspx"),
                        ("Applications, Forms and Fees, Shire of Capel", "https://www.capel.wa.gov.au/plan-build/building-services/applications-forms-fees.aspx"),
                        ("Completing Your Project, Shire of Capel", "https://www.capel.wa.gov.au/plan-build/building-services/completing-your-project.aspx")]}
