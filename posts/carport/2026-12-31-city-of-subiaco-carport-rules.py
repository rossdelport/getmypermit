BODY = """
<h2>Subiaco's carport rules depend on your policy area</h2>
<p>The City of Subiaco's Residential Development policy (LPP 1.1, reviewed July 2026) splits the city into <strong>policy areas</strong>. Areas 1 and 2 are the character areas the City wants to keep, and they have their own carport rules. Area 3 mostly follows the standard R-Codes. You can find your policy area on the City's online map (Intramaps).</p>

<h2>Policy areas 1 and 2: where the carport goes</h2>
<p>Carports and garages should be:</p>
<ul>
<li>At the <strong>rear</strong> of the lot, if you have access from a right-of-way (laneway), or</li>
<li>At least <strong>1 m behind the main building line</strong> (the front wall of the house), if access is from the street.</li>
</ul>

<h2>Policy area 1: carports in the front setback</h2>
<p>Only if there's no other option:</p>
<ul>
<li>Garages aren't allowed in the front setback area.</li>
<li>A <strong>single width</strong> carport in the front or side street setback is allowed where carports are common in the surrounding area.</li>
<li>It must be no wider than <strong>50% of the house frontage</strong> and leave a clear view between the house and the street.</li>
<li>It must be built to the minimum size in the Australian Standard, and be <strong>lightly framed and roofed</strong>.</li>
</ul>

<h2>Policy area 2: carports in the front setback</h2>
<p>A carport can be in the front or side street setback if it's built to the minimum Australian Standard size and is lightly framed and roofed, so the house can still be seen from the street.</p>

<h2>Garage doors</h2>
<p>In these areas, a garage door and its supports shouldn't take up more than 50% of the main building line seen from the street.</p>

<h2>If you don't meet the rules</h2>
<p>Apply for planning approval. The City judges it on keeping the house the main feature of the street and fitting the neighbourhood character. Removing a carport is exempt from planning approval under LPP 7.7. You'll always need a building permit to build one. Councils vary, so check your lot. See <a href="/front-setback-carport-calculator">front setback calculator</a>, <a href="/carport-vs-garage">carport vs garage</a> and <a href="/carport-site-plan">carport site plan</a>.</p>
"""

FAQS = [
    ("Can I build a carport in my front yard in Subiaco?",
     "In policy areas 1 and 2, only if there's no other option or it's lightly framed and built to the minimum standard size. In area 1 it must be single width and no wider than half the house frontage."),
    ("Where should a carport go in Subiaco?",
     "At the rear if you have laneway access, or at least 1 m behind the front wall of the house."),
    ("Can I build a garage in the front setback in Subiaco?",
     "Not in policy area 1. Garages aren't acceptable in the front setback area there."),
    ("How do I find my policy area in Subiaco?",
     "Check the policy area map in LPP 1.1 or the City's online Intramaps."),
]


def page(S):
    return {"path": "city-of-subiaco-carport-rules.html", "published": "2026-12-31", "type": "Council guide", "icon": "pin",
            "card": "City of Subiaco carport rules: policy areas, 1 m behind the house, front setback carports.",
            "title": "City of Subiaco Carport Rules (2026)",
            "desc": "City of Subiaco carport rules from LPP 1.1: policy areas 1 and 2, carports at the rear or 1 m behind the main building line, single width front carports, 50% frontage and garage doors.",
            "eyebrow": "Council guide", "h1": "City of Subiaco carport rules", "crumb": "Subiaco carports",
            "answer": "<p>In Subiaco's character areas (policy areas 1 and 2), carports should be at the <strong>rear</strong> or at least <strong>1 m behind the front of the house</strong>. A lightly framed, minimum size carport in the front setback is only allowed in limited cases. A building permit is always needed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/front-setback-carport-calculator", "Front setback calculator"), ("/carport-vs-garage", "Carport vs garage"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Local Planning Policy 1.1 Residential Development (Low and Medium Density), City of Subiaco", "https://www.subiaco.wa.gov.au/media/j2rfqm2e/attachment-1-modified-local-planning-policy-11-residential-design-low-and-medium-density.pdf"),
                        ("Local Planning Policy 7.7 Development Approval Exemptions, City of Subiaco", "https://www.subiaco.wa.gov.au/media/enpewcbj/local-planning-policy-7-7-development-approval-exemptions_.pdf")]}
