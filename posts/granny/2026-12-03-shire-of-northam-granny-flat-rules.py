BODY = """
<h2>Do you need planning approval?</h2>
<p>The Shire of Northam's ancillary dwellings sheet says you <strong>don't</strong> need planning (development) approval on a <strong>Residential</strong> lot if:</p>
<ul>
<li>There's already a house on the lot.</li>
<li>The lot is at least <strong>450 m²</strong>.</li>
<li>The granny flat meets all the R-Codes deemed-to-comply rules.</li>
</ul>
<p>You <strong>do</strong> need planning approval on <strong>Rural</strong>, <strong>Rural Residential</strong> and <strong>Rural Smallholding</strong> lots. Granny flats aren't allowed in other zones. More in <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>How big can it be?</h2>
<table>
<tr><th>Zone</th><th>Maximum size</th></tr>
<tr><td>Residential</td><td>70 m² (R-Codes)</td></tr>
<tr><td>Rural zones</td><td>100 m² (Shire policy LPP13)</td></tr>
</table>
<p>Verandahs, garages and carports don't count towards the size. Try the <a href="/granny-flat-size-calculator">granny flat size calculator</a>.</p>

<h2>Where it can go</h2>
<ul>
<li><strong>Residential:</strong> anywhere that meets the R-Codes setbacks. See <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</li>
<li><strong>Rural:</strong> within <strong>50 m</strong> of the main house, not in front of it, and inside the building envelope if your lot has one.</li>
</ul>
<p>The granny flat should match the colours and style of the main house.</p>

<h2>Building permit</h2>
<p>Every granny flat needs a building permit from the Shire, lodged after any planning approval.</p>

<h2>Transportables, sheds and septics</h2>
<ul>
<li>Second-hand or transportable buildings are fine if in good condition and they suit the house. "Dongas" usually aren't allowed unless upgraded, for example with new cladding or a verandah, and a bond may apply.</li>
<li>Turning a shed into a granny flat means meeting current building rules for energy, bushfire, wind and structure, which can be slow and costly.</li>
<li>If the house and granny flat together have <strong>6 or more bedrooms</strong>, you'll need a separate or upgraded septic system, approved before the building permit.</li>
</ul>
<p>Questions: Shire of Northam planning on (08) 9622 6100.</p>
"""

FAQS = [
    ("Do I need planning approval for a granny flat in Northam?",
     "Not on a Residential lot of 450 m² or more with an existing house, if it meets the R-Codes. Rural zones always need it."),
    ("How big can a granny flat be in Northam?",
     "70 m² on Residential land and 100 m² in rural zones, not counting verandahs, garages or carports."),
    ("Can I use a transportable as a granny flat in Northam?",
     "Yes if it's in good condition and suits the main house. Dongas usually need upgrading first."),
    ("Do I need a new septic for a granny flat in Northam?",
     "If the house and granny flat together have 6 or more bedrooms, yes, a separate or upgraded system is needed."),
]


def page(S):
    return {"path": "shire-of-northam-granny-flat-rules.html", "published": "2026-12-03", "type": "Council guide", "icon": "pin",
            "card": "Shire of Northam granny flat rules: 70 m² in town, 100 m² rural, 450 m² lot rule, 50 m from the house on rural land, transportables and septics.",
            "title": "Shire of Northam Granny Flat Rules (2026)",
            "desc": "Shire of Northam granny flat rules: when planning approval is needed, 70 m² and 100 m² size limits, the 450 m² lot rule, rural siting within 50 m, transportables, dongas and septic upgrades.",
            "eyebrow": "Council guide", "h1": "Shire of Northam granny flat rules", "crumb": "Northam granny flat rules",
            "answer": "<p>In the Shire of Northam, a granny flat on a Residential lot of at least <strong>450 m²</strong> with a house doesn't need planning approval if it meets the R-Codes, up to <strong>70 m²</strong>. Rural zones allow up to <strong>100 m²</strong> but need planning approval. Every granny flat needs a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flat without planning approval"), ("/granny-flat-size-calculator", "Granny flat size calculator"), ("/granny-flat-setbacks-wa", "Granny flat setbacks WA")],
            "sources": [("Ancillary dwellings information sheet, Shire of Northam", "https://www.northam.wa.gov.au/documents/1001/ancillary-dwelling")]}
