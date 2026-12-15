BODY = """
<h2>The short version</h2>
<table>
<tr><th>Rule</th><th>Shire of Denmark</th></tr>
<tr><td>Maximum internal floor area</td><td><strong>70 m²</strong>, generally, under the R-Codes</td></tr>
<tr><td>How many</td><td>1 per site with a single house or grouped dwelling</td></tr>
<tr><td>Building permit</td><td>Always, before construction</td></tr>
<tr><td>Planning approval</td><td>Maybe. A compliant granny flat may be exempt</td></tr>
</table>

<h2>Good to know</h2>
<ul>
<li>You can generally rent it to people who aren't family.</li>
<li>It doesn't create a separate title or allow subdivision.</li>
<li>Short-term (holiday) letting may need extra planning and registration.</li>
<li>Bushfire risk, wastewater, slope or existing buildings can add requirements.</li>
</ul>
<p>See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>Before you apply</h2>
<ul>
<li><strong>Planning:</strong> it must still meet local setback rules. Ask Planning Services to confirm the exemption.</li>
<li><strong>Services:</strong> check power and water capacity early.</li>
<li><strong>Wastewater:</strong> if you're not on sewer, talk to Environmental Health first. A new or changed septic system may need approval.</li>
<li><strong>Builder:</strong> work over $20,000 generally needs a registered builder or approved owner-builder. Home indemnity insurance is generally needed with a registered builder.</li>
<li><strong>CTF levy:</strong> 0.2% for work over $100,000, paid before construction.</li>
</ul>

<h2>What to lodge</h2>
<ul>
<li>A BA1 or BA2 form and the estimated value including GST.</li>
<li>Planning approval, or proof it isn't needed.</li>
<li>Site plan (about 1:200), floor plan, elevations (about 1:100 at A3) and cross sections.</li>
<li>Site classification, wind classification and structural engineering.</li>
<li>Builder or owner-builder details, and the fees and levies.</li>
<li>Where needed: a BA3 certificate (BA1 only), energy efficiency report, BAL assessment and wastewater approval.</li>
</ul>
<p>Plans must be professionally drawn. More in <a href="/granny-flat-setbacks-wa">granny flat setbacks</a> and <a href="/granny-flat-parking">granny flat parking</a>. Call (08) 9848 0300.</p>
"""

FAQS = [
    ("How big can a granny flat be in the Shire of Denmark?",
     "Generally up to 70 m² internal floor area under the R-Codes, with one per site."),
    ("Do I need planning approval for a granny flat in Denmark?",
     "Not always. A granny flat that meets all planning rules, including local setbacks, may be exempt. A building permit is always needed."),
    ("Can I rent out a granny flat in Denmark?",
     "Generally yes, including to people who aren't family. Short-term letting may need extra approvals."),
    ("What if my Denmark property isn't on sewer?",
     "Talk to the Shire's Environmental Health team first. A new or altered septic system may need approval."),
]


def page(S):
    return {"path": "shire-of-denmark-granny-flat-rules.html", "published": "2026-12-16", "type": "Council guide", "icon": "pin",
            "card": "Shire of Denmark granny flat rules: 70 m² limit, planning exemption, septic, renting and what to lodge.",
            "title": "Shire of Denmark Granny Flat Rules (2026)",
            "desc": "Shire of Denmark granny flat rules: the 70 m² limit, when planning approval isn't needed, septic and services, renting, owner-builders, CTF levy and the permit checklist.",
            "eyebrow": "Council guide", "h1": "Shire of Denmark granny flat rules", "crumb": "Denmark granny flats",
            "answer": "<p>In the Shire of Denmark, a granny flat can generally be up to <strong>70 m²</strong>, with one per site. It always needs a building permit, but may not need planning approval if it meets every planning rule. You can generally rent it to non-family.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-setbacks-wa", "Granny flat setbacks in WA"), ("/granny-flat-parking", "Granny flat parking")],
            "sources": [("Building Information Sheet: Ancillary Dwelling, Shire of Denmark", "https://www.denmark.wa.gov.au/documents/11817/building-information-sheet-ancillary-dwellings")]}
