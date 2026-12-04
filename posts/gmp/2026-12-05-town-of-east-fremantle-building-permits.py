BODY = """
<h2>What needs a building permit</h2>
<p>The Town of East Fremantle says a building permit is needed before you start most building work. That includes new buildings, additions and alterations, changes to ground levels, pools, spas and pool fences, and commercial fit-outs. Some small sheds, patios, pergolas and shade sails are exempt (see below). For the general rules, read <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Small structures that may not need one</h2>
<ul>
<li><strong>Shed:</strong> one shed under 10 m² and under 2.4 m high.</li>
<li><strong>Patio:</strong> freestanding, 10 m² or less, and no more than 2.4 m high.</li>
<li><strong>Pergola:</strong> 20 m² or less and no more than 2.4 m high.</li>
<li><strong>Shade sail:</strong> 10 m² or less and no more than 2.4 m high.</li>
</ul>
<p>Planning approval may still be needed, so the Town suggests calling Regulatory Services on 9339 9339.</p>

<h2>Two ways to apply</h2>
<table>
<tr><th>Application</th><th>Used for</th><th>Town's time limit</th></tr>
<tr><td>Certified (BA1)</td><td>Any building. You get a Certificate of Design Compliance from a private building surveyor first.</td><td>10 business days</td></tr>
<tr><td>Uncertified (BA2)</td><td>Houses and Class 10 structures such as sheds, patios, pergolas, retaining walls and pools.</td><td>25 business days</td></tr>
</table>
<p>If the Town asks for more information, you have <strong>21 business days</strong> to send it, or the application can be refused and the fee kept. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>
<p>The Town prefers applications by email as PDFs to admin@eastfremantle.wa.gov.au, or in person at the Town Hall, 135 Canning Highway.</p>

<h2>The infrastructure bond</h2>
<p>Every building and demolition permit in East Fremantle comes with a refundable bond to cover damage to roads, footpaths, kerbs and drains:</p>
<table>
<tr><th>Value of work</th><th>Bond</th></tr>
<tr><td>Under $20,000</td><td>$1,500</td></tr>
<tr><td>$20,001 to $100,000</td><td>$3,000</td></tr>
<tr><td>$100,001 to $2 million, or any corner lot</td><td>$5,000</td></tr>
<tr><td>Demolition permits</td><td>$5,000</td></tr>
</table>
<p>To get it back, the builder lodges a BA7 notice of completion within 7 days and the verge must be fully cleared and restored. Refunds take about <strong>5 weeks</strong>. More in <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</p>

<h2>New thresholds from 1 July 2026</h2>
<ul>
<li>A registered builder is only needed for sheds, carports and garages if the work is over <strong>$50,000</strong> (up from $20,000). For other work, $20,000 still applies.</li>
<li>The Construction Training Fund levy (0.2%) now only applies to work over <strong>$100,000</strong>.</li>
<li>Owner-builders doing house work over $20,000 still need approval from the Building Services Board first.</li>
</ul>

<h2>Demolition</h2>
<p>A demolition permit (BA5) is decided within 10 business days. You'll need a site plan, a rat baiting certificate, services disconnected, WorkSafe details, and an engineer's sign-off for partial demolitions.</p>
"""

FAQS = [
    ("How long does a building permit take in East Fremantle?",
     "Up to 10 business days for a certified BA1, or 25 business days for an uncertified BA2."),
    ("What is the East Fremantle infrastructure bond?",
     "A refundable bond on every building and demolition permit, from $1,500 for work under $20,000 up to $5,000 for bigger jobs, corner lots and demolitions."),
    ("Do I need a permit for a small shed in East Fremantle?",
     "Not for one shed under 10 m² and under 2.4 m high. Bigger sheds need a permit."),
    ("Do I need a registered builder for a carport in East Fremantle?",
     "From 1 July 2026, only if the work is over $50,000."),
]


def page(S):
    return {"path": "town-of-east-fremantle-building-permits.html", "published": "2026-12-05", "type": "Council guide", "icon": "pin",
            "card": "Town of East Fremantle building permits: BA1 vs BA2 timeframes, small structure exemptions, the infrastructure bond and the new 2026 thresholds.",
            "title": "Town of East Fremantle Building Permits (2026)",
            "desc": "Town of East Fremantle building permit guide: what needs a permit, small shed and patio exemptions, 10 vs 25 day timeframes, infrastructure bond amounts, 2026 builder and CTF thresholds, and demolition.",
            "eyebrow": "Council guide", "h1": "Town of East Fremantle building permits", "crumb": "East Fremantle building permits",
            "answer": "<p>In the Town of East Fremantle, most building work needs a permit. Certified (BA1) applications are decided within <strong>10 business days</strong> and uncertified (BA2) within <strong>25</strong>. Every permit also carries a refundable infrastructure bond of <strong>$1,500 to $5,000</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Building permits, applications and forms, Town of East Fremantle", "https://www.eastfremantle.wa.gov.au/development/building/building-applications.aspx"),
                        ("Sheds, pergolas, patios and shade sails, Town of East Fremantle", "https://www.eastfremantle.wa.gov.au/development/building/sheds-pergolas-patios-and-shade-sails.aspx")]}
