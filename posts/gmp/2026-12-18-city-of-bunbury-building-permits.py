BODY = """
<h2>Do you need a building permit in Bunbury?</h2>
<p>The City of Bunbury says you may need a building permit before you start building work. Most new homes, additions, sheds, patios and pools need one. Some small structures are exempt. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Certified (BA1) or uncertified (BA2)?</h2>
<ul>
<li><strong>Certified (BA1):</strong> you hire a private building surveyor, who checks the plans and issues a BA3 certificate of design compliance. The City then has up to <strong>10 business days</strong> to issue the permit.</li>
<li><strong>Uncertified (BA2):</strong> a City building surveyor checks the plans. The City has up to <strong>25 business days</strong>, and the BA3 is issued with the permit.</li>
</ul>
<p>More in <a href="/ba1-vs-ba2">BA1 vs BA2</a>. The City has a separate checklist for each type.</p>

<h2>How to lodge</h2>
<ul>
<li>By email to info@bunbury.wa.gov.au.</li>
<li>In person at the City's Administration Building, 4 Stephen Street.</li>
<li>By mail to PO Box 21, Bunbury WA 6231.</li>
</ul>

<h2>Construction Training Fund levy</h2>
<p>If the estimated cost of work is over <strong>$100,000</strong>, pay the CTF levy first and include proof of payment with your application.</p>

<h2>Other forms you may need</h2>
<ul>
<li><strong>BA13</strong> to approve work already built without a permit. See <a href="/check-if-building-is-approved">check if a building is approved</a>.</li>
<li><strong>BA20</strong> if work will affect a neighbour's land.</li>
<li><strong>BA22</strong> to extend the time on a permit.</li>
<li><strong>BA7</strong> notice of completion when the work is done.</li>
</ul>
<p>Call the City on 9792 7000 to check your project. Council fees are set out in its yearly schedule of fees.</p>
"""

FAQS = [
    ("How long does a building permit take in Bunbury?",
     "Up to 10 business days for a certified (BA1) application and up to 25 for an uncertified (BA2) one."),
    ("How do I lodge a building permit in Bunbury?",
     "By email to info@bunbury.wa.gov.au, in person at the Administration Building, or by mail to PO Box 21, Bunbury WA 6231."),
    ("Do I need to pay the CTF levy in Bunbury?",
     "Yes, if the estimated cost of work is over $100,000. Include the receipt with your application."),
    ("What if I built without a permit in Bunbury?",
     "You can apply for a building approval certificate using form BA13."),
]


def page(S):
    return {"path": "city-of-bunbury-building-permits.html", "published": "2026-12-18", "type": "Council guide", "icon": "pin",
            "card": "City of Bunbury building permits: BA1 vs BA2 timeframes, how to lodge and the CTF levy.",
            "title": "City of Bunbury Building Permits (2026)",
            "desc": "City of Bunbury building permits: certified and uncertified applications, 10 and 25 business day timeframes, how to lodge by email, in person or mail, and the CTF levy.",
            "eyebrow": "Council guide", "h1": "City of Bunbury building permits", "crumb": "Bunbury building permits",
            "answer": "<p>In the City of Bunbury, most building work needs a permit before it starts. The City has up to <strong>10</strong> business days for a certified (BA1) application and <strong>25</strong> for an uncertified (BA2) one. Lodge by email, in person or by mail.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/check-if-building-is-approved", "Check if a building is approved")],
            "sources": [("Building Applications, Forms & Fees, City of Bunbury", "https://www.bunbury.wa.gov.au/building-and-planning-services/building-services/building-application-forms")]}
