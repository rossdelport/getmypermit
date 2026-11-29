
BODY = """
<h2>When you need a building permit</h2>
<p>The City of Bayswater says most new buildings, additions and structural changes need a building permit before work starts. Some small jobs are exempt, and some jobs also need planning approval first.</p>

<h2>Common jobs that usually don't need a permit</h2>
<ul>
<li><strong>Sheds</strong> of 10 m² or less, no more than 2.4 m high and not attached to another building.</li>
<li><strong>Pergolas</strong> up to 20 m².</li>
<li><strong>Patios</strong> up to 10 m².</li>
<li><strong>Shade sails</strong> up to 20 m².</li>
<li><strong>Water tanks</strong> up to 5,000 litres.</li>
<li><strong>Retaining walls</strong> up to 0.5 m that don't hold back a neighbour's ground or support other work.</li>
<li>Fences allowed under the City's local law, small masts, solar panels and evaporative coolers.</li>
</ul>
<p>Exempt work still has to meet the building rules and the R-Codes. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>When you also need planning approval</h2>
<p>You'll usually need planning (development) approval first if the local planning scheme asks for it, or if your plans don't meet the R-Codes or the City's Residential Development Policy. Bayswater's policy (adopted September 2026) sets its own limits for things like outbuildings and carports, but it doesn't apply to heritage places, bushfire prone land or work that removes trees. Read <a href="/development-approval-vs-building-permit">development approval vs building permit</a>.</p>

<h2>BA1 or BA2</h2>
<p>Lodge a BA1 if a private building surveyor has certified your plans, or a BA2 if you want the City to check them. The City aims to decide a BA1 within <strong>10 business days</strong> and a BA2 within <strong>25 business days</strong>, counted from the day after you lodge. Not sure which? See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Owner-builders</h2>
<p>If you're building it yourself and the work is worth more than <strong>$20,000</strong>, you need owner-builder approval from the state before the City can issue your permit.</p>

<h2>When the work is finished</h2>
<p>Lodge a <strong>BA7</strong> notice of completion with the City once the building work is done.</p>

<h2>Old plans and unapproved work</h2>
<p>You can ask the City for a plan search to see what's already approved on your property. If something was built without a permit, Bayswater offers retrospective approval. Call the City on 08 9272 0622.</p>
"""

FAQS = [
    ("Do I need a building permit in Bayswater?",
     "For most new buildings, additions and structural work, yes. Small sheds, pergolas, patios, shade sails, tanks and low retaining walls can be exempt."),
    ("How long does a Bayswater building permit take?",
     "The City aims for 10 business days for a BA1 and 25 business days for a BA2, counted from the day after you lodge."),
    ("Do I need owner-builder approval in Bayswater?",
     "Yes, if you're building it yourself and the work is worth more than $20,000."),
    ("Can I get approval for work already built in Bayswater?",
     "Yes. The City offers retrospective approval for unapproved work. Call 08 9272 0622."),
]


def page(S):
    return {"path": "city-of-bayswater-building-permits.html", "published": "2026-11-30", "type": "Council guide", "icon": "pin",
            "card": "City of Bayswater building permits: what's exempt, when you need planning approval too, BA1 vs BA2 timeframes and retrospective approval.",
            "title": "City of Bayswater Building Permits (2026)",
            "desc": "City of Bayswater building permits: which small jobs are exempt, when planning approval is needed, BA1 and BA2 timeframes, owner-builders over $20,000, BA7 and retrospective approval.",
            "eyebrow": "Council guide", "h1": "City of Bayswater building permits", "crumb": "Bayswater building permits",
            "answer": "<p>In the City of Bayswater, most building work needs a <strong>building permit</strong>. Small jobs like a freestanding shed up to <strong>10 m²</strong> or a pergola up to <strong>20 m²</strong> are usually exempt. The City aims to decide a BA1 in <strong>10</strong> business days and a BA2 in <strong>25</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/development-approval-vs-building-permit", "Development approval vs building permit"), ("/ba1-vs-ba2", "BA1 vs BA2")],
            "sources": [("Making changes to your property, City of Bayswater", "https://www.bayswater.wa.gov.au/home-and-property/renovating-your-home-or-property/making-changes-to-your-property"),
                        ("Sheds, pergolas and outdoor structures, City of Bayswater", "https://www.bayswater.wa.gov.au/home-property/renovating-your-home-property/sheds,-pergolas-and-outdoor-structures"),
                        ("Residential Development Policy (adopted 22 Sep 2026), City of Bayswater", "https://www.bayswater.wa.gov.au/online-services/forms-and-publications/policies/2026/residential-development-policy")]}
