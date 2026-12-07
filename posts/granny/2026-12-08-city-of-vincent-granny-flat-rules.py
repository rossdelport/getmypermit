BODY = """
<h2>When you don't need planning approval</h2>
<p>The City of Vincent says a granny flat (ancillary dwelling) doesn't need development approval if it meets <strong>all</strong> the R-Codes and Built Form Policy deemed-to-comply requirements. If it misses any of them, you apply for planning approval. Heritage-protected properties always need approval. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>The main requirements</h2>
<table>
<tr><th>Requirement</th><th>What Vincent looks for</th></tr>
<tr><td>Lot size</td><td>At least 350 m²</td></tr>
<tr><td>Size</td><td>Plot ratio area of 70 m² or less (verandahs, eaves and storerooms don't count)</td></tr>
<tr><td>Position</td><td>Behind the line of the main house</td></tr>
<tr><td>Look</td><td>Colours, roof pitch and materials that don't dominate the main house</td></tr>
<tr><td>Open space</td><td>The main house must still meet its open space and outdoor living area (for example 50% and 30 m² at R20)</td></tr>
</table>
<p>It also has to meet the usual rules on boundary setbacks, height, privacy, landscaping and site works. See <a href="/granny-flat-setbacks-wa">granny flat setbacks in WA</a>.</p>

<h2>Parking</h2>
<ul>
<li>Within 800 m of a train station or 250 m of a high-frequency bus route: no extra bay needed.</li>
<li>Further away: one extra on-site bay. Street parking doesn't count.</li>
</ul>
<p>More in <a href="/granny-flat-parking">granny flat parking</a>.</p>

<h2>Strata lots</h2>
<p>Granny flats are only allowed on green title lots, or survey strata lots with no common property.</p>

<h2>If you do need planning approval</h2>
<ul>
<li>The City has 60 days to decide, or 90 if neighbours are consulted.</li>
<li>Approval lasts <strong>2 years</strong>, so building must be substantially started in that time.</li>
<li>Use the City's alterations and additions checklist.</li>
</ul>

<h2>Building permit</h2>
<p>A building permit is needed for <strong>every</strong> granny flat, whether or not planning approval is. Call the City on 9273 6000 or email mail@vincent.wa.gov.au.</p>
"""

FAQS = [
    ("Do I need planning approval for a granny flat in Vincent?",
     "Not if it meets all the deemed-to-comply rules. Heritage-protected properties always need approval."),
    ("How big can a granny flat be in Vincent?",
     "Up to 70 m² plot ratio area to skip planning approval, on a lot of at least 350 m²."),
    ("Does a granny flat need a car bay in Vincent?",
     "Only if your lot is more than 800 m from a train station and 250 m from a high-frequency bus route."),
    ("Can I build a granny flat on a strata lot in Vincent?",
     "Only on a survey strata lot with no common property, or a green title lot."),
]


def page(S):
    return {"path": "city-of-vincent-granny-flat-rules.html", "published": "2026-12-08", "type": "Council guide", "icon": "pin",
            "card": "City of Vincent granny flat rules: 70 m² and 350 m² lot limits, parking near transport, strata rules and approvals.",
            "title": "City of Vincent Granny Flat Rules (2026)",
            "desc": "City of Vincent granny flat rules: when planning approval isn't needed, 70 m² size and 350 m² lot limits, parking near trains and buses, strata lots, heritage and building permits.",
            "eyebrow": "Council guide", "h1": "City of Vincent granny flat rules", "crumb": "Vincent granny flats",
            "answer": "<p>In the City of Vincent, a granny flat up to <strong>70 m²</strong> on a lot of at least <strong>350 m²</strong> doesn't need planning approval if it meets every deemed-to-comply rule. Heritage properties always do. Every granny flat needs a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks in WA")],
            "sources": [("Planning Information Sheet: Ancillary Dwellings (Granny Flats), City of Vincent", "https://www.vincent.wa.gov.au/Profiles/vincent/Assets/ClientData/Planning_Information_Sheets/Planning_Information_Sheet_-_Ancillary_Dwellings_-__August_2022_.pdf")]}
