BODY = """
<h2>Do you need a permit for a carport in Albany?</h2>
<p>Yes. The City of Albany says carports and garages always need a building permit. Development approval may also be needed, depending on your property and the carport. For example, location in the front setback can matter. Try our <a href="/front-setback-carport-calculator">front setback carport calculator</a>.</p>

<h2>Who can build it?</h2>
<p>Carports are usually Class 10a structures. The City says builder registration isn't required for Class 10a work under <strong>$50,000</strong>. Engineering documents may still be needed, depending on size and design.</p>

<h2>Replacing an old carport?</h2>
<p>Replacing an existing carport doesn't automatically remove the need for approval. A building permit, development approval or both may still apply.</p>

<h2>Water Corporation</h2>
<p>Water Corporation approval may be needed to protect water and sewer pipes. Check before you lodge.</p>

<h2>Lodging and timeframes</h2>
<ul>
<li>Lodge online, with the single application form, or by email to Building Services.</li>
<li>The City has <strong>10 business days</strong> for a certified (BA1) application and <strong>25</strong> for an uncertified (BA2) one.</li>
<li>Permits are generally valid for <strong>2 years</strong>.</li>
</ul>
<p>You'll need a site plan. See <a href="/carport-site-plan">carport site plan</a> and <a href="/attached-vs-freestanding-carport">attached vs freestanding carports</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Albany?",
     "Yes. The City says carports always need a building permit. Development approval may also apply."),
    ("Do I need a registered builder for a carport in Albany?",
     "Not for Class 10a work under $50,000, according to the City."),
    ("How long does a carport permit take in Albany?",
     "Up to 10 business days for a certified (BA1) application or 25 for an uncertified (BA2) one."),
    ("Can I replace my old carport without approval in Albany?",
     "Not automatically. A permit, development approval or both may still be required."),
]


def page(S):
    return {"path": "city-of-albany-carport-rules.html", "published": "2026-12-20", "type": "Council guide", "icon": "pin",
            "card": "City of Albany carport rules: permit always needed, builder rules and timeframes.",
            "title": "City of Albany Carport Rules (2026)",
            "desc": "City of Albany carport rules: why every carport needs a building permit, development approval, Class 10a builder rules, replacing carports and permit timeframes.",
            "eyebrow": "Council guide", "h1": "City of Albany carport rules", "crumb": "Albany carport rules",
            "answer": "<p>In the City of Albany, every carport needs a <strong>building permit</strong>, and development approval may also apply. Builder registration isn't needed for Class 10a work under <strong>$50,000</strong>. The City has 10 or 25 business days to decide.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-site-plan", "Carport site plan"), ("/attached-vs-freestanding-carport", "Attached vs freestanding carports")],
            "sources": [("Sheds, Outbuildings & Water Tanks, City of Albany", "https://www.albany.wa.gov.au/develop-build-do-business/building-structures/sheds-outbuildings-water-tanks.aspx"), ("Building Applications, City of Albany", "https://www.albany.wa.gov.au/develop-build-do-business/building-structures/building-approvals-permits/applications.aspx")]}
