BODY = """
<h2>Before you lodge</h2>
<p>The City of Albany says to check first whether your project needs a building permit, which form you need, and what plans to prepare. Some small structures are exempt. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>BA1 or BA2?</h2>
<ul>
<li><strong>Certified (BA1):</strong> a private building surveyor certifies the plans first. The City has <strong>10 business days</strong> to decide.</li>
<li><strong>Uncertified (BA2):</strong> the City does the certification as part of its assessment. The City has <strong>25 business days</strong>.</li>
</ul>
<p>These are legal time limits. It can take longer if information is missing. More in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to lodge</h2>
<ul>
<li><strong>Online portal:</strong> for builders who lodge often. You need to register first. The portal takes only one document, so email the rest.</li>
<li><strong>Single application form:</strong> for one-off applicants. The City checks it and phones you to take payment.</li>
<li><strong>Email:</strong> send the form and all plans to Building Services. An Information Officer phones you to arrange payment. Don't put card details in the email.</li>
</ul>
<p>Unsure about council fees or the CTF levy? Call Development Services on 6820 3040 before paying, as errors can cause delays.</p>

<h2>After the permit</h2>
<ul>
<li>Building permits are generally valid for <strong>2 years</strong>. Apply for an extension before it runs out if you need more time.</li>
<li>When work is done, lodge a <strong>notice of completion</strong>. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</li>
<li>If work stops early, lodge a notice of cessation.</li>
</ul>
<p>Don't start any work until every approval and the permit are issued.</p>
"""

FAQS = [
    ("How long does a building permit take in Albany?",
     "10 business days for a certified (BA1) application and 25 for an uncertified (BA2) one, if the application is complete."),
    ("How do I lodge a building permit in Albany?",
     "Through the online portal, the single application form, or by email to Building Services. The City phones you to take payment."),
    ("How long is an Albany building permit valid?",
     "Generally 2 years. You can apply for an extension before it expires."),
    ("Who do I call about building permits in Albany?",
     "Development Services on 6820 3040."),
]


def page(S):
    return {"path": "city-of-albany-building-permits.html", "published": "2026-12-20", "type": "Council guide", "icon": "pin",
            "card": "City of Albany building permits: BA1 vs BA2 timeframes, ways to lodge and what happens next.",
            "title": "City of Albany Building Permits (2026)",
            "desc": "City of Albany building permits: certified and uncertified applications, 10 and 25 business day timeframes, lodging online or by email, payment and permit life.",
            "eyebrow": "Council guide", "h1": "City of Albany building permits", "crumb": "Albany building permits",
            "answer": "<p>In the City of Albany, you lodge a BA1 (certified) or BA2 (uncertified) application online or by email. The City has <strong>10</strong> business days for BA1 and <strong>25</strong> for BA2. Permits are generally valid for <strong>2 years</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Building Applications, City of Albany", "https://www.albany.wa.gov.au/develop-build-do-business/building-structures/building-approvals-permits/applications.aspx")]}
