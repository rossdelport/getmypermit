BODY = """
<h2>When do you need a building permit in Vincent?</h2>
<p>The City of Vincent says building permits are needed for new buildings and structures, and for additions or alterations to existing ones. If you've just been granted development approval, you'll likely need a building permit next. You can only start work once the permit is issued. Some small structures are exempt. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>
<p>When the total value of work is over <strong>$20,000</strong>, the permit can usually only be issued to a registered builder or an owner-builder. Check with our <a href="/owner-builder-checker">owner-builder checker</a>.</p>

<h2>BA1 or BA2?</h2>
<ul>
<li><strong>Certified (BA1):</strong> a private building surveyor checks the plans and issues a BA3 certificate. Required for shops, offices and other Class 2 to 9 buildings, optional for houses, sheds, pools and patios. The City has <strong>10 business days</strong>.</li>
<li><strong>Uncertified (BA2):</strong> the City's building surveyors check the plans. Only for houses, granny flats, sheds, pools, patios and retaining walls. The City has <strong>25 business days</strong>.</li>
</ul>
<p>More in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to lodge</h2>
<ul>
<li>By email to the City's building inbox.</li>
<li>In person at 244 Vincent Street, Leederville (corner of Loftus Street).</li>
<li>By mail to PO Box 82, Leederville WA 6902.</li>
</ul>
<p>Pay your Construction Training Fund levy online before lodging, where it applies, and include the receipt.</p>

<h2>If the City asks for more information</h2>
<p>You'll get a letter and have <strong>21 calendar days</strong> to respond. The City can refuse an incomplete application, but says it works with applicants to avoid that. You can ask in writing for more time.</p>

<h2>After the permit</h2>
<ul>
<li>A building permit lasts <strong>2 years</strong>. You can ask in writing for an extension, with reasons and proof work has substantially started.</li>
<li>The builder must lodge a <strong>BA7 notice of completion</strong> within 7 days of finishing. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</li>
</ul>
"""

FAQS = [
    ("Do I need a building permit in the City of Vincent?",
     "For new buildings, structures, additions and alterations, usually yes. Work can't start until the permit is issued."),
    ("How do I lodge a building permit in Vincent?",
     "By email, in person at 244 Vincent Street, Leederville, or by mail to PO Box 82, Leederville WA 6902."),
    ("How long does a building permit take in Vincent?",
     "10 business days for a certified (BA1) application and 25 for an uncertified (BA2) one."),
    ("How long is a Vincent building permit valid?",
     "Two years from the date it's issued. Extensions can be requested in writing."),
]


def page(S):
    return {"path": "city-of-vincent-building-permits.html", "published": "2026-12-16", "type": "Council guide", "icon": "pin",
            "card": "City of Vincent building permits: when you need one, BA1 vs BA2, how to lodge and timeframes.",
            "title": "City of Vincent Building Permits (2026)",
            "desc": "City of Vincent building permits: when one is needed, certified vs uncertified applications, how to lodge by email, mail or in person, timeframes, permit life and the BA7.",
            "eyebrow": "Council guide", "h1": "City of Vincent building permits", "crumb": "Vincent building permits",
            "answer": "<p>In the City of Vincent, you need a building permit for new buildings, structures, additions and alterations before work starts. Certified (BA1) applications take up to <strong>10</strong> business days and uncertified (BA2) up to <strong>25</strong>. A permit lasts <strong>2 years</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/owner-builder-checker", "Owner-builder checker"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Building, demolition and occupancy permits, City of Vincent", "https://www.vincent.wa.gov.au/plan-build/build/apply.aspx")]}
