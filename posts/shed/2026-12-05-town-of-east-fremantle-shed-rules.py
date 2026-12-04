BODY = """
<h2>When a shed needs a permit</h2>
<p>The Town of East Fremantle says a building permit is needed for any outbuilding over <strong>10 m²</strong>. You can have <strong>one</strong> outbuilding under 10 m² and under <strong>2.4 m</strong> high without a building permit. A second small shed, or one that's taller, needs a permit. More in <a href="/garden-shed-approval">garden shed approval</a>.</p>
<p>Even when no building permit is needed, planning approval may be. The Town suggests calling Regulatory Services on 9339 9339 to speak to a planner or building surveyor.</p>

<h2>How to apply</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> the usual choice for sheds. The Town has <strong>25 business days</strong> to decide.</li>
<li><strong>Certified (BA1):</strong> optional. A private building surveyor checks the plans first, then the Town has <strong>10 business days</strong>.</li>
</ul>
<p>If the Town asks for more information, you have 21 business days to provide it. Email PDFs to admin@eastfremantle.wa.gov.au or lodge at the Town Hall. Get your documents ready with the <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>The infrastructure bond</h2>
<p>Every building permit in East Fremantle, even a small shed, comes with a refundable bond to protect the verge, footpath and kerb. For work under $20,000 it's <strong>$1,500</strong>, and <strong>$5,000</strong> on a corner lot. You get it back after the builder lodges a BA7 and the verge is cleared and restored, which usually takes about 5 weeks.</p>

<h2>Who can build it</h2>
<p>From 1 July 2026, you only need a registered builder for a shed, carport or garage if the work is over <strong>$50,000</strong>. Below that, you can build it yourself or use anyone you like. See <a href="/what-is-a-class-10a-building">what is a Class 10a building</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in East Fremantle?",
     "Yes if it's over 10 m². One shed under 10 m² and under 2.4 m high is allowed without a building permit."),
    ("Can I have two small sheds without a permit in East Fremantle?",
     "No. The Town's exemption covers one outbuilding under 10 m²."),
    ("Is there a bond for a shed permit in East Fremantle?",
     "Yes. Every building permit has an infrastructure bond, $1,500 for work under $20,000 or $5,000 on a corner lot."),
    ("Do I need a registered builder for a shed in East Fremantle?",
     "From 1 July 2026, only if the work is over $50,000."),
]


def page(S):
    return {"path": "town-of-east-fremantle-shed-rules.html", "published": "2026-12-05", "type": "Council guide", "icon": "pin",
            "card": "Town of East Fremantle shed rules: one small shed under 10 m² is exempt, permit timeframes, the infrastructure bond and the $50,000 builder rule.",
            "title": "Town of East Fremantle Shed Rules (2026)",
            "desc": "Town of East Fremantle shed rules: permit needed over 10 m², one small shed under 2.4 m exempt, BA1 vs BA2 timeframes, the $1,500 infrastructure bond and the $50,000 builder threshold.",
            "eyebrow": "Council guide", "h1": "Town of East Fremantle shed rules", "crumb": "East Fremantle shed rules",
            "answer": "<p>In the Town of East Fremantle, a shed over <strong>10 m²</strong> needs a building permit. One shed under 10 m² and under <strong>2.4 m</strong> high is allowed without one. Every permit comes with a refundable infrastructure bond, from <strong>$1,500</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/garden-shed-approval", "Garden shed approval"), ("/shed-permit-checklist", "Shed permit checklist"), ("/what-is-a-class-10a-building", "What is a Class 10a building")],
            "sources": [("Sheds, pergolas, patios and shade sails, Town of East Fremantle", "https://www.eastfremantle.wa.gov.au/development/building/sheds-pergolas-patios-and-shade-sails.aspx"),
                        ("Building permits, applications and forms, Town of East Fremantle", "https://www.eastfremantle.wa.gov.au/development/building/building-applications.aspx")]}
