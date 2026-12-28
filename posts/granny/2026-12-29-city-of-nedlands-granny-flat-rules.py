BODY = """
<h2>Building a new granny flat</h2>
<p>On residential land in the City of Nedlands, the state R-Code rules apply. A granny flat (ancillary dwelling) of up to <strong>70 m&sup2;</strong> that meets the R-Codes usually needs no planning approval, and anyone can live in it. You still need a building permit. Heritage-listed places and lots that don't meet the R-Codes need planning approval first. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>Older granny flats with "family only" rules</h2>
<p>This is where Nedlands is different. Under its old Town Planning Scheme No. 2, many granny flats were approved on condition that only <strong>members of the owner's family</strong> could live in them. Some properties also had "over 55s" dwellings limited to people aged 55 or over or people with a disability.</p>
<p>The City's policy LPP 1.2 (reviewed March 2024) says these occupancy limits <strong>no longer need to be kept</strong>. But they don't disappear on their own. The restriction stays on your property until you go through the removal process.</p>

<h2>How the restriction was recorded</h2>
<ul>
<li>A condition on the original development approval, and</li>
<li>A notification on your Certificate of Title (often a Section 70A notification), a restrictive covenant, or a restriction on a strata plan.</li>
</ul>

<h2>How to remove it</h2>
<ol>
<li><strong>Apply to amend your development approval</strong>, asking the City to remove the condition that only family members can live in the granny flat.</li>
<li><strong>Remove the notification from your title</strong> through Landgate once the City approves. You'll work with both the City and Landgate.</li>
</ol>
<p>Over 55s dwellings need a change of use application instead, and must then meet the R-Code site area and parking rules for normal dwellings.</p>

<h2>Why it matters</h2>
<p>Removing the restriction means you can rent the granny flat to anyone, and buyers won't be put off by a family-only clause. Check your title before you sell or rent. Ask the City's Building and Health teams whether any building or health approval is also needed. Councils vary. See <a href="/granny-flat-parking">granny flat parking</a> and <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</p>
"""

FAQS = [
    ("Can I rent out my granny flat in Nedlands?",
     "New granny flats under the R-Codes can be rented to anyone. Older ones with a family-only condition need that condition removed first."),
    ("How do I remove a family-only condition on a Nedlands granny flat?",
     "Apply to the City to amend the development approval, then remove the title notification through Landgate."),
    ("Does the family-only restriction disappear automatically in Nedlands?",
     "No. It stays on the property until the owner completes the removal process."),
    ("How big can a granny flat be in Nedlands?",
     "Up to 70 m2 without planning approval on residential lots that meet the R-Codes."),
]


def page(S):
    return {"path": "city-of-nedlands-granny-flat-rules.html", "published": "2026-12-29", "type": "Council guide", "icon": "pin",
            "card": "City of Nedlands granny flat rules: 70 m2 under the R-Codes and removing old family-only rules.",
            "title": "City of Nedlands Granny Flat Rules (2026)",
            "desc": "City of Nedlands granny flat rules: 70 m2 under the R-Codes, and how to remove old family-only and over 55s occupancy restrictions under LPP 1.2 and through Landgate.",
            "eyebrow": "Council guide", "h1": "City of Nedlands granny flat rules", "crumb": "Nedlands granny flats",
            "answer": "<p>In the City of Nedlands, a new granny flat of up to <strong>70 m&sup2;</strong> that meets the R-Codes usually needs no planning approval. Older granny flats approved as <strong>family only</strong> keep that restriction until the owner has the approval amended and the title notification removed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks")],
            "sources": [("LPP 1.2 Removal of Occupancy Restrictions, City of Nedlands", "https://www.nedlands.wa.gov.au/documents/804/12-removal-of-occupancy-restrictions"),
                        ("Procedure for the Removal of Notifications on Title, City of Nedlands", "https://www.nedlands.wa.gov.au/documents/925/12a-appendix-1-procedure-for-the-removal-of-notifications-on-title-(over-55s-accommodation-ancillary-dwellings)"),
                        ("Granny flat info sheet, WA Planning", "https://www.planning.wa.gov.au/docs/default-source/planning-reform/pr-info-sheet-granny-flat.pdf")]}
