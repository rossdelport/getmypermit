BODY = """
<h2>Planning approval, a building permit, or both</h2>
<p>The City of Melville says a new house or addition may need planning (development) approval, a building permit, or both. Some small works don't need planning approval, such as:</p>
<ul>
<li>A cubbyhouse up to 10 m², with walls no higher than 2.4 m, not in the street setback and not within 1 m of more than one boundary.</li>
<li>A water tank up to 5,000 L that isn't in the street setback (height limits apply near boundaries).</li>
<li>Solar panels flat on the roof, if the home isn't heritage listed.</li>
</ul>
<p>The City has a full planning exemptions page, and you can ask for a "deemed-to-comply check" if you're unsure.</p>

<h2>How long it takes</h2>
<table>
<tr><th>Application</th><th>City's target</th></tr>
<tr><td>Planning, no neighbour or agency consultation</td><td>60 days</td></tr>
<tr><td>Planning, with consultation</td><td>90 days</td></tr>
<tr><td>Certified building permit (BA1)</td><td>10 business days</td></tr>
<tr><td>Uncertified building permit (BA2)</td><td>25 business days</td></tr>
</table>
<p>See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Only one request for more information</h2>
<p>Melville now makes just <strong>one</strong> formal request for missing information. If you don't supply it within <strong>21 days</strong>, the City decides the application on what it has, which can mean a refusal. So send a complete application the first time. The City has checklists and a fact sheet for residential dwellings.</p>

<h2>Fees and bonds</h2>
<ul>
<li>For a dwelling over $20,000: application fee 0.19% and Building Services Levy 0.137% of the contract price.</li>
<li>Verge bond of <strong>$1,900</strong> plus a $100 inspection fee for projects over $20,000.</li>
<li>A $75 fee to store materials on the verge.</li>
<li>Since 1 July 2026, the City no longer collects the CTF levy. Pay it directly to the Construction Training Fund and include the receipt if work is over $100,000.</li>
</ul>

<h2>Other things to know</h2>
<ul>
<li>Your site plan must show how stormwater will be handled. The City has a stormwater calculator.</li>
<li>Owner-builders need a certificate for work over $20,000 before the permit is issued. Try our <a href="/owner-builder-checker">owner-builder checker</a>.</li>
<li>Noisy work only 7am to 7pm Monday to Saturday.</li>
<li>Lodge a BA7 notice of completion when you finish. See <a href="/ba7-notice-of-completion">BA7 notice of completion</a>.</li>
</ul>
<p>Most applications can be lodged and tracked online. Call (08) 9364 0666.</p>
"""

FAQS = [
    ("How long does a building permit take in Melville?",
     "Up to 10 business days for a certified BA1, or 25 business days for an uncertified BA2."),
    ("How long does planning approval take in Melville?",
     "The City aims for 60 days, or 90 days if neighbours or other agencies need to be consulted."),
    ("What is the Melville verge bond?",
     "$1,900 plus a $100 non-refundable inspection fee for building projects over $20,000."),
    ("What happens if I miss the City's information request?",
     "Melville makes only one request. After 21 days it decides on what it has, which may mean refusal."),
]


def page(S):
    return {"path": "city-of-melville-building-permits.html", "published": "2026-12-08", "type": "Council guide", "icon": "pin",
            "card": "City of Melville building permits: planning vs building approval, timeframes, the one-request rule, verge bond and fees.",
            "title": "City of Melville Building Permits (2026)",
            "desc": "City of Melville building permit guide: planning exemptions, 60/90 day planning and 10/25 day permit timeframes, the one information request rule, verge bond, fees and CTF changes.",
            "eyebrow": "Council guide", "h1": "City of Melville building permits", "crumb": "Melville building permits",
            "answer": "<p>In the City of Melville, a certified BA1 is decided within <strong>10 business days</strong> and an uncertified BA2 within <strong>25</strong>. The City makes only one request for missing information, so lodge a complete application. Projects over $20,000 pay a <strong>$1,900</strong> verge bond.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/owner-builder-checker", "Owner-builder checker"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Building or Renovating a House, City of Melville", "https://www.melvillecity.com.au/planning-and-building/building-or-renovating/building-or-renovating-a-house"),
                        ("Building Permit, City of Melville (ABLIS)", "https://ablis.business.gov.au/service/wa/building-permit-city-of-melville/23088")]}
