BODY = """
<h2>Why almost everything needs a permit in Karratha</h2>
<p>The City of Karratha is in <strong>wind Region D</strong>, the cyclonic zone. The WA Building Regulations have some exemptions for minor structures, like small garden sheds, but the City says most of these <strong>don't apply in Karratha</strong> because of the cyclone risk. So almost all building work needs a building permit before you start, including shade sails and sea containers. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a> for how it works elsewhere in WA.</p>

<h2>Certified or uncertified</h2>
<ul>
<li><strong>BA1 (certified):</strong> a private building surveyor checks your plans and issues a Certificate of Design Compliance first. Any building type can go this way. The City then has <strong>10 business days</strong>.</li>
<li><strong>BA2 (uncertified):</strong> only for houses (Class 1) and sheds, carports, patios, pools and similar (Class 10). The City's surveyor does the assessment, within <strong>25 business days</strong>.</li>
</ul>
<p>See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Builders and owner-builders</h2>
<ul>
<li>Work valued over <strong>$20,000</strong> needs a registered builder, or an owner-builder licence from the state before you apply. See the <a href="/owner-builder-checker">owner-builder checker</a>.</li>
<li>Owner-builder approval can only be given <strong>once every six years</strong>.</li>
<li>Pools, fencing and shade sails (Class 10b) don't need a registered builder, whatever they cost.</li>
<li>The value you write on the form is a valuation set by the regulations, not just what you pay.</li>
</ul>

<h2>Do you need planning approval too?</h2>
<p>A house usually doesn't need separate planning approval in Karratha, unless it varies the R-Codes, is a second-hand house moved from another lot, or is a caretaker's dwelling on commercial or industrial land. Sea containers always need planning approval.</p>

<h2>Energy rules</h2>
<p>New homes and additions must meet the energy efficiency rules of the National Construction Code for <strong>Climate Zone 1</strong>, which covers Karratha.</p>

<h2>How to lodge</h2>
<p>Use the state BA forms. Email your application to the City's Building Services team or hand it in at Customer Service in the main administration building. To see what's already approved on your property, lodge a Building Information Request. Building Services: (08) 9186 8555. Councils vary, so check before you start.</p>
"""

FAQS = [
    ("Do small sheds need a permit in Karratha?",
     "Usually yes. Most of the WA exemptions for minor structures don't apply in Karratha because it is in cyclonic wind Region D."),
    ("How long does a building permit take in Karratha?",
     "10 business days for a certified application or 25 business days for an uncertified one."),
    ("Can I be an owner-builder in Karratha?",
     "Yes. Work over $20,000 needs an owner-builder licence first, and you can only get one every six years."),
    ("Does a house need planning approval in Karratha?",
     "Usually not, unless it varies the R-Codes, is a relocated second-hand house or is a caretaker's dwelling."),
]


def page(S):
    return {"path": "city-of-karratha-building-permits.html", "published": "2026-12-30", "type": "Council guide", "icon": "pin",
            "card": "City of Karratha building permits: cyclone zone rules, BA1 vs BA2, builders and lodging.",
            "title": "City of Karratha Building Permits (2026)",
            "desc": "How building permits work in the City of Karratha: why most exemptions don't apply in cyclonic wind Region D, BA1 vs BA2 timeframes, builders, owner-builders and how to lodge.",
            "eyebrow": "Council guide", "h1": "City of Karratha building permits", "crumb": "Karratha building permits",
            "answer": "<p>The City of Karratha is in <strong>cyclonic wind Region D</strong>, so almost all building work needs a <strong>building permit</strong>, even small jobs exempt elsewhere in WA. Certified (BA1) applications take <strong>10 business days</strong> and uncertified (BA2) <strong>25</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/owner-builder-checker", "Owner-builder checker")],
            "sources": [("Building Applications General Information (BIS 001), City of Karratha", "https://www.karratha.wa.gov.au/system/files/bis_001_-_building_applications_-_general_information.pdf"),
                        ("Submit a building application, City of Karratha", "https://www.karratha.wa.gov.au/building-and-land/applications-forms-and-fees/submit-building-application"),
                        ("New builds, extensions and alterations, City of Karratha", "https://www.karratha.wa.gov.au/building-and-land/buildings-and-structures/new-builds-extensions-and-alterations")]}
