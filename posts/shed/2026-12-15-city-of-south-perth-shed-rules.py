BODY = """
<h2>Does a shed need a permit in South Perth?</h2>
<p>The City of South Perth lists carports, sheds, garages and workshops as needing a building permit before any work starts. Only small sheds that meet the state exemption are let off, usually <strong>10 m² or less and 2.4 m or lower</strong>. Check yours with our <a href="/shed-size-checker">shed size checker</a>. If unsure, call Building Services on 9474 0777.</p>

<h2>Planning approval first</h2>
<p>If your shed needs development approval, get it first. The City's checklist asks for the approval number and reminds you to read <strong>every planning condition</strong>, especially ones that must be met before you lodge the building permit.</p>

<h2>What to lodge</h2>
<p>The City's shed or garage checklist asks for:</p>
<ul>
<li>A BA1 (certified) or BA2 (uncertified) form with all owners named, materials, costs, the applicant's contact details and the builder's signature.</li>
<li>A certificate of design compliance from a registered building surveyor, for a BA1 only.</li>
<li>A site plan at 1:200 showing the shed's size and position, all existing structures, and distances to the boundaries.</li>
<li>Construction drawings at 1:100: floor plan, elevations and a cross-section.</li>
<li>Signed structural engineer's drawings with footing details.</li>
<li>The Construction Training Fund levy form or receipt, for work over <strong>$20,000</strong>, per the City's checklist.</li>
</ul>
<p>Company-owned properties need proof of who can sign. Missing items can see your application returned. Our <a href="/shed-permit-checklist">shed permit checklist</a> covers the same ground.</p>

<h2>How long it takes</h2>
<p>The City has up to <strong>10 business days</strong> for a certified application and <strong>25 business days</strong> for an uncertified one, counted from when you pay. Applications are lodged online through mySouthPerth.</p>

<h2>Good to know</h2>
<p>A shed or garage is a Class 10a building. Read <a href="/what-is-a-class-10a-building">what a Class 10a building is</a>. Building fees are in the City's fees and charges schedule.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in South Perth?",
     "Usually yes. The City lists sheds, garages and workshops as needing a building permit. Small sheds meeting the state exemption, usually 10 m² or less and 2.4 m or lower, don't."),
    ("What do I need to lodge for a shed in South Perth?",
     "A BA1 or BA2 form, a 1:200 site plan, 1:100 floor plan, elevations and section, and signed engineer's footing details."),
    ("How long does a shed permit take in South Perth?",
     "Up to 10 business days for a certified application and 25 for an uncertified one, from when you pay."),
    ("Do I need planning approval for a shed in South Perth?",
     "Sometimes. If you do, get it first and meet any conditions before lodging the building permit."),
]


def page(S):
    return {"path": "city-of-south-perth-shed-rules.html", "published": "2026-12-15", "type": "Council guide", "icon": "pin",
            "card": "City of South Perth shed rules: when you need a permit, the shed checklist, engineering and timeframes.",
            "title": "City of South Perth Shed Rules (2026)",
            "desc": "City of South Perth shed and garage rules: when a building permit is needed, planning conditions, the City's shed checklist, engineering, the CTF levy and processing times.",
            "eyebrow": "Council guide", "h1": "City of South Perth shed rules", "crumb": "South Perth shed rules",
            "answer": "<p>In the City of South Perth, sheds, garages and workshops need a building permit before work starts, unless they meet the small-shed exemption. You need a 1:200 site plan, 1:100 drawings and signed engineering. The City has up to <strong>10</strong> or <strong>25</strong> business days to decide.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/what-is-a-class-10a-building", "What is a Class 10a building?")],
            "sources": [("Building Permit Application Checklist: Shed or Garage, City of South Perth", "https://southperth.wa.gov.au/docs/default-source/4-develop/building/building-approvals/shed-or-garage-building-application-checklist-.pdf?sfvrsn=f603a5bd_3"),
                        ("Building Approvals, City of South Perth", "https://southperth.wa.gov.au/development/building/building-approvals")]}
