BODY = """
<h2>Shed or garage?</h2>
<p>The Shire of Boddington defines a <strong>shed</strong> as an enclosed, non-habitable structure separate from the house. A <strong>garage</strong> is any roofed structure, other than a carport, built for one or more vehicles.</p>

<h2>Do I need a building permit?</h2>
<p>Not if the shed is freestanding, <strong>10 m² or less</strong> and no higher than <strong>2.4 m</strong>. Every other outbuilding needs a permit. Check with our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Where it can go (residential zones)</h2>
<ul>
<li>Not in the front yard (front setback area).</li>
<li>Under 9 m long: generally <strong>1 m</strong> from side and rear boundaries.</li>
<li>Over 9 m long: generally <strong>1.5 m</strong> from side and rear boundaries.</li>
<li>Next to a secondary street: <strong>1.5 m</strong>, whatever the length.</li>
</ul>
<p>Outside residential zones, or if your lot has a development envelope, talk to Planning on 08 9883 4999. On rural blocks see <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>What to lodge (BA2)</h2>
<ul>
<li>A site plan at 1:200 with levels, finished floor and ground levels, setbacks, any septic system and a north point.</li>
<li>A floor plan at 1:100 with room sizes, windows and doors.</li>
<li>Elevations at 1:100 with natural ground level and roof pitch.</li>
<li>Cross sections with structural details and wall heights.</li>
<li>Specifications and structural engineer's details.</li>
<li>Builder or owner-builder details where required, and a BAL report if bushfire prone.</li>
</ul>
<p>Check with the Shire's planning and health teams first. More in our <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>Timeframes and after approval</h2>
<ul>
<li>Uncertified (BA2): up to <strong>25 business days</strong>. The Shire issues the design certificate.</li>
<li>Certified (BA1): up to <strong>10 business days</strong>, with a private surveyor's certificate.</li>
<li>If more information is asked for, you have <strong>21 days</strong>, or the application may be refused.</li>
<li>Permits usually last <strong>2 years</strong>, with up to 6 more months on request for a fee.</li>
<li>The builder lodges a BA7 notice of completion within 7 days of finishing.</li>
</ul>
"""

FAQS = [
    ("What size shed can I build without a permit in Boddington?",
     "A freestanding shed of 10 m² or less and no higher than 2.4 m."),
    ("How close to the boundary can a shed be in Boddington?",
     "In residential zones, generally 1 m for sheds under 9 m long and 1.5 m for longer ones. Secondary street boundaries need 1.5 m."),
    ("Can I put a shed in my front yard in Boddington?",
     "No. The Shire doesn't allow sheds in the front setback area."),
    ("How long does a shed permit take in Boddington?",
     "Up to 25 business days for an uncertified application and 10 for a certified one."),
]


def page(S):
    return {"path": "shire-of-boddington-shed-rules.html", "published": "2026-12-16", "type": "Council guide", "icon": "pin",
            "card": "Shire of Boddington shed rules: the 10 m² exemption, 1 m and 1.5 m setbacks, front yards and what to lodge.",
            "title": "Shire of Boddington Shed Rules (2026)",
            "desc": "Shire of Boddington shed and garage rules: the 10 m² and 2.4 m exemption, 1 m and 1.5 m boundary setbacks, no front yard sheds, the BA2 checklist and timeframes.",
            "eyebrow": "Council guide", "h1": "Shire of Boddington shed rules", "crumb": "Boddington shed rules",
            "answer": "<p>In the Shire of Boddington, a freestanding shed of <strong>10 m² or less</strong> and no higher than 2.4 m doesn't need a permit. Anything else does. In residential zones, sheds can't go in the front yard and are generally set back <strong>1 m</strong>, or <strong>1.5 m</strong> if over 9 m long.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("Information Sheet and Checklist: Sheds and Garages, Shire of Boddington", "https://www.boddington.wa.gov.au/documents/22700/information-sheet-and-checklist-sheds-and-garages")]}
