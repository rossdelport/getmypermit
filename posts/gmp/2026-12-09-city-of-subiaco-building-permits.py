BODY = """
<h2>What needs a building permit in Subiaco</h2>
<p>The City of Subiaco says a building permit is needed for any work that builds a structure, alters or extends one, or changes ground levels. Its list includes:</p>
<ul>
<li>New homes, additions and alterations.</li>
<li>Sheds, garages and workshops.</li>
<li>Patios, verandahs, gazebos and pergolas.</li>
<li>Swimming pools and spas.</li>
<li>Retaining walls.</li>
</ul>
<p>Some very small work is exempt under WA's building rules. Councils vary on the details, so check with the City if you're unsure.</p>

<h2>Certified or uncertified</h2>
<table>
<tr><th>Application</th><th>Who checks the plans</th><th>Time limit</th></tr>
<tr><td>BA1 (certified)</td><td>A private building surveyor, who issues a Certificate of Design Compliance</td><td>10 business days</td></tr>
<tr><td>BA2 (uncertified)</td><td>The City. Only for homes and Class 10 structures like sheds, fences and pools</td><td>25 business days</td></tr>
</table>
<p>If the City asks for more information, you have 21 days to provide it. The City has a separate lodgement checklist for each type. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Bonds and extra paperwork</h2>
<ul>
<li>Every building or demolition application pays a standard <strong>bond and inspection fee</strong>. The City publishes an information pack and FAQs on bonds and refunds.</li>
<li>Storing materials on the verge needs a licence (the City's verge permit).</li>
<li>For strata, duplex or shared properties, you need written consent from the other owners or the strata company.</li>
<li>The City has templates for construction and demolition management plans for small projects, plus sand drift and sediment control guidelines.</li>
</ul>

<h2>Lodging</h2>
<p>Lodge online, by email to building@subiaco.wa.gov.au, or book an appointment on 9237 9222. Building fees are set out in the City's 2025-26 schedule of fees.</p>

<h2>Need old plans?</h2>
<p>Owners can request copies of approved plans through the City's My Account portal. It can take up to 10 business days.</p>

<h2>After you finish</h2>
<p>Lodge a BA7 notice of completion when work is done. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>. Owner-builders should check the <a href="/owner-builder-checker">owner-builder checker</a> first.</p>
"""

FAQS = [
    ("How long does a building permit take in Subiaco?",
     "Up to 10 business days for a certified BA1, or 25 business days for an uncertified BA2."),
    ("Is there a bond for building in Subiaco?",
     "Yes. Building and demolition applications pay a standard bond and an inspection fee."),
    ("How do I lodge a building permit in Subiaco?",
     "Online, by email to building@subiaco.wa.gov.au, or by appointment on 9237 9222."),
    ("Can I get copies of my house plans from Subiaco?",
     "Yes. Owners can request approved plans through My Account. It can take up to 10 business days."),
]


def page(S):
    return {"path": "city-of-subiaco-building-permits.html", "published": "2026-12-09", "type": "Council guide", "icon": "pin",
            "card": "City of Subiaco building permits: what needs one, BA1 vs BA2 timeframes, bonds, verge licence and how to lodge.",
            "title": "City of Subiaco Building Permits (2026)",
            "desc": "City of Subiaco building permit guide: what needs a permit, BA1 and BA2 timeframes, the standard bond and inspection fee, verge licence, strata consent and how to lodge.",
            "eyebrow": "Council guide", "h1": "City of Subiaco building permits", "crumb": "Subiaco building permits",
            "answer": "<p>In the City of Subiaco, sheds, patios, pergolas, pools, retaining walls and home additions need a building permit. A certified BA1 is decided within <strong>10 business days</strong> and an uncertified BA2 within <strong>25</strong>. Every application pays a standard bond and inspection fee.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/ba7-notice-of-completion", "BA7 notice of completion"), ("/owner-builder-checker", "Owner-builder checker")],
            "sources": [("Building applications and forms, City of Subiaco", "https://www.subiaco.wa.gov.au/plan-build/build-renovate/forms-permits/building-applications-and-forms/"),
                        ("Building Permit, City of Subiaco (ABLIS)", "https://ablis.business.gov.au/service/wa/building-permit-city-of-subiaco/23125")]}
