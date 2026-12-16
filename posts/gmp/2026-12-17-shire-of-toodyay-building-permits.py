BODY = """
<h2>What needs a building permit in Toodyay?</h2>
<p>The Shire of Toodyay says it's an offence to start building work without a permit. Work that usually needs one includes:</p>
<ul>
<li>Sheds, garages and workshops (some exemptions apply).</li>
<li>Patios, verandahs, gazebos and pergolas (some exemptions apply).</li>
<li>Retaining walls over <strong>500 mm</strong> high.</li>
<li>Additions and alterations to houses, including granny flats.</li>
<li>Water tanks over <strong>5,000 litres</strong>.</li>
<li>Pools, spas and pool safety barriers.</li>
</ul>
<p>Small structures can be exempt. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>. Get any planning or health approval first, before you lodge.</p>

<h2>How long the Shire has to decide</h2>
<ul>
<li><strong>Certified (BA1):</strong> 10 business days. Demolition permits and building approval certificates are also 10 days.</li>
<li><strong>Uncertified (BA2):</strong> 25 business days. Only for houses, sheds, patios and other Class 1a and Class 10 work.</li>
</ul>
<p>The clock starts the day after a complete application arrives. More in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to lodge</h2>
<ul>
<li>In person at the Shire Administration Office, 8.30am to 4.30pm weekdays.</li>
<li>By email to records@toodyay.wa.gov.au.</li>
<li>By post to PO Box 96, Toodyay WA 6566.</li>
</ul>
<p>All fees are paid when you lodge. The Shire's fee isn't refunded if the application is refused.</p>

<h2>If the Shire asks for more</h2>
<p>You have <strong>21 days</strong> from a written request to send extra information. If you don't, or the application is incomplete, the Shire can refuse it and keep the fee. A refusal can be appealed to the State Administrative Tribunal.</p>

<h2>Already built without a permit?</h2>
<p>A building approval certificate (BA13) can approve unauthorised work on a house or Class 10 structure. The Shire may require removal if the application fails.</p>

<h2>When you finish</h2>
<p>The builder must lodge a <strong>BA7 notice of completion</strong> within 7 days. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</p>
"""

FAQS = [
    ("Do I need a building permit in the Shire of Toodyay?",
     "Usually yes for sheds, patios, additions, granny flats, pools and retaining walls over 500 mm. Some small structures are exempt."),
    ("How do I lodge a building application in Toodyay?",
     "In person at the Shire office on weekdays, by email to records@toodyay.wa.gov.au, or by post to PO Box 96, Toodyay WA 6566."),
    ("How long does a Toodyay building permit take?",
     "Up to 10 business days for a certified (BA1) application and 25 for an uncertified (BA2) one, from the day after a complete application arrives."),
    ("What if I already built without a permit in Toodyay?",
     "You can apply for a building approval certificate. If it's refused, the Shire may require the work to be removed."),
]


def page(S):
    return {"path": "shire-of-toodyay-building-permits.html", "published": "2026-12-17", "type": "Council guide", "icon": "pin",
            "card": "Shire of Toodyay building permits: what needs one, BA1 vs BA2 timeframes and how to lodge.",
            "title": "Shire of Toodyay Building Permits (2026)",
            "desc": "Shire of Toodyay building permits: what needs a permit, 10 and 25 business day timeframes, how to lodge in person, by email or post, and what happens after.",
            "eyebrow": "Council guide", "h1": "Shire of Toodyay building permits", "crumb": "Toodyay building permits",
            "answer": "<p>In the Shire of Toodyay you need a building permit before most building work, including sheds, patios, additions and retaining walls over <strong>500 mm</strong>. The Shire has <strong>10</strong> business days for a certified (BA1) application and <strong>25</strong> for an uncertified (BA2) one.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/check-if-building-is-approved", "Check if a building is approved")],
            "sources": [("The building process, Shire of Toodyay", "https://www.toodyay.wa.gov.au/plan-develop-build/building/the-building-process.aspx")]}
