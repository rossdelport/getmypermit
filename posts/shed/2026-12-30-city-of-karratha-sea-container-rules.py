BODY = """
<h2>Do you need approval for a sea container?</h2>
<p>Yes, twice over. The City of Karratha says <strong>every sea container</strong> needs both a <strong>building permit</strong> and <strong>planning approval</strong>. Karratha is in cyclonic wind Region D, so a container has to be tied down properly. Call Planning Services on 9186 8555 before you buy or deliver one.</p>

<h2>What to send with the building permit</h2>
<ul>
<li>A full site plan at <strong>1:200 or larger</strong>, showing the container's size and where it sits in relation to your boundaries and other buildings.</li>
<li><strong>Engineering details of the tie-down</strong> method.</li>
</ul>
<p>Either the owner or the company installing the container can apply. See the <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>How close to the boundary?</h2>
<p>Under the National Construction Code, an outbuilding like a container needs at least <strong>900 mm</strong> between it and the boundary, and 900 mm between it and the eaves of your house. If you can't fit that, a fire wall may be needed.</p>

<h2>Planning rules on residential lots</h2>
<p>The City's Residential Development policy (LPP 07, reviewed July 2026) sets these rules:</p>
<ul>
<li><strong>One container</strong> per dwelling site.</li>
<li>Not on a vacant lot.</li>
<li>Behind the front building line of the house, and <strong>fully screened</strong> from the street and public areas.</li>
<li>Single storey only. No stacking.</li>
<li>It counts toward your total shed area: all outbuildings together up to <strong>10% of the lot, to a maximum of 90 m&sup2;</strong>, with walls up to <strong>3.6 m</strong> and a ridge up to <strong>4.5 m</strong>, outside the street setbacks.</li>
</ul>
<p>The City may add conditions on colour, screening, fencing and landscaping so the container fits the street. See the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Container or shed?</h2>
<p>A container can be quick, but the approvals, tie-down engineering and screening add time. Compare it with a standard shed before you decide. Councils vary, so check your lot. See <a href="/rural-shed-approval">rural shed approval</a>.</p>
"""

FAQS = [
    ("Do I need approval for a sea container in Karratha?",
     "Yes. The City requires a building permit and planning approval for every sea container."),
    ("How many sea containers can I have in Karratha?",
     "On a residential lot, one per dwelling site, behind the house and screened from view."),
    ("How close to the boundary can a sea container be in Karratha?",
     "At least 900 mm from the boundary and from the house eaves, or a fire wall may be needed."),
    ("Can I stack sea containers in Karratha?",
     "No. On residential lots they should be single storey only."),
]


def page(S):
    return {"path": "city-of-karratha-sea-container-rules.html", "published": "2026-12-30", "type": "Council guide", "icon": "pin",
            "card": "City of Karratha sea container rules: permit and planning, tie-down, 900 mm setback, one per lot.",
            "title": "City of Karratha Sea Container Rules (2026)",
            "desc": "City of Karratha sea container rules: building permit and planning approval always needed, tie-down engineering, 900 mm setback, one per lot, screening and the 90 m2 outbuilding limit.",
            "eyebrow": "Council guide", "h1": "City of Karratha sea container rules", "crumb": "Karratha sea containers",
            "answer": "<p>In the City of Karratha, every sea container needs a <strong>building permit</strong> and <strong>planning approval</strong>, with engineered cyclone tie-downs. On residential lots you can usually have <strong>one</strong>, behind the house, screened from the street and at least <strong>900 mm</strong> from the boundary.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-permit-checklist", "Shed permit checklist"), ("/shed-size-checker", "Shed size checker"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("Sea containers, City of Karratha", "https://www.karratha.wa.gov.au/building-and-land/buildings-and-structures/sea-containers"),
                        ("Local Planning Policy 07 Residential Development Requirements, City of Karratha", "https://www.karratha.wa.gov.au/sites/default/files/2026-08/LPP%2007%20-%20Residential%20Development%20Requirements_0.pdf")]}
