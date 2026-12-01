BODY = """
<h2>When a shed needs a building permit in Cockburn</h2>
<p>The City of Cockburn says you need a building permit for a shed if <strong>either</strong> of these applies:</p>
<ul>
<li>The floor area is more than <strong>10 m²</strong>.</li>
<li>Any part of the wall is more than <strong>2.4 m</strong> high.</li>
</ul>
<p>So most garden sheds bigger than about 3 m by 3 m need a permit. More in <a href="/garden-shed-approval">garden shed approval</a>.</p>

<h2>How close to the fence and house</h2>
<p>The City says that <strong>with a valid planning approval</strong>, a shed can be built up to the boundary. But for fire separation it must be at least <strong>900 mm from the house wall</strong> or <strong>450 mm from the house eaves</strong>, whichever is less. If that can't be done, the shed must be <strong>900 mm from the boundary</strong>.</p>
<p>See <a href="/how-close-can-a-shed-be-to-the-fence">how close a shed can be to the fence</a>.</p>

<h2>Who can build it</h2>
<p>The City notes that from <strong>1 July 2026</strong>, you only need a registered building contractor for a shed, garage or carport if the work is <strong>$50,000 or more</strong> (up from $20,000). Homeowners can still choose to use a registered builder.</p>

<h2>Applying for the permit</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> lodged straight with the City for sheds and other Class 10 structures. The City has <strong>25 business days</strong>.</li>
<li><strong>Certified (BA1):</strong> optional for sheds. A private building surveyor gives you a Certificate of Design Compliance first, and the City then has <strong>10 business days</strong>.</li>
</ul>
<p>You lodge online through the City's eProperty system. If the City asks for more information, you have <strong>21 calendar days</strong> to give it, or the application can be refused and the fee kept. Get your plans ready with our <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>When it's built</h2>
<p>The builder named on the permit must lodge a BA7 notice of completion within <strong>7 days</strong> of finishing.</p>

<h2>Free advice first</h2>
<p>The City offers free pre-lodgement meetings at its Spearwood office. Call 9411 3608 to book, or 9411 3444 for general building questions.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Cockburn?",
     "Yes if it's over 10 m² in floor area or any wall is over 2.4 m high."),
    ("Can I build a shed on the boundary in Cockburn?",
     "The City says yes with a valid planning approval, as long as it's at least 900 mm from the house wall or 450 mm from the eaves. Otherwise keep it 900 mm from the boundary."),
    ("Do I need a registered builder for a shed in Cockburn?",
     "From 1 July 2026, only if the shed work is $50,000 or more. You can still choose to use one."),
    ("How long does a shed permit take in Cockburn?",
     "Up to 25 business days for an uncertified application, or 10 business days for a certified one."),
]


def page(S):
    return {"path": "city-of-cockburn-shed-rules.html", "published": "2026-12-02", "type": "Council guide", "icon": "pin",
            "card": "City of Cockburn shed rules: the 10 m² and 2.4 m permit trigger, boundary and house setbacks, the new $50,000 builder rule and how to apply.",
            "title": "City of Cockburn Shed Rules (2026)",
            "desc": "City of Cockburn shed rules: permit needed over 10 m² or 2.4 m walls, boundary sheds with planning approval, 900 mm from the house, the $50,000 builder threshold, BA1 vs BA2 and timeframes.",
            "eyebrow": "Council guide", "h1": "City of Cockburn shed rules", "crumb": "Cockburn shed rules",
            "answer": "<p>In the City of Cockburn, a shed needs a building permit if it's over <strong>10 m²</strong> or any wall is over <strong>2.4 m</strong> high. With planning approval it can go on the boundary, but it must stay <strong>900 mm</strong> from the house wall (or 450 mm from the eaves).</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/garden-shed-approval", "Garden shed approval"), ("/how-close-can-a-shed-be-to-the-fence", "How close can a shed be to the fence"), ("/shed-permit-checklist", "Shed permit checklist")],
            "sources": [("Pergolas, sheds, shade sails and water tanks, City of Cockburn", "https://www.cockburn.wa.gov.au/Building-Planning-and-Roads/Applications-and-Permits/Pergolas-Sheds-Shade-Sails-and-Water-Tanks"),
                        ("Building permit application, City of Cockburn", "https://www.cockburn.wa.gov.au/Building-Planning-and-Roads/Applications-and-Permits/Building-permit")]}
