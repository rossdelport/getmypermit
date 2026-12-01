BODY = """
<h2>What counts as a carport</h2>
<p>The Shire of Capel defines a carport as a roofed structure for one or more vehicles that is <strong>not enclosed and has no door</strong>. Add walls and a door and it's a garage. See <a href="/enclose-a-carport">enclosing a carport</a>.</p>

<h2>Do you need a building permit?</h2>
<ul>
<li>A <strong>freestanding</strong> structure of <strong>10 m² or less</strong> and no more than <strong>2.4 m</strong> high doesn't need a permit.</li>
<li><strong>Any carport attached to another building needs a permit</strong>, whatever its size or height.</li>
</ul>
<p>Since a normal car space is bigger than 10 m², nearly every carport needs one. Check yours with <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Planning and health approval</h2>
<p>The Shire says development approval or health approval <strong>may</strong> be needed before you lodge the building permit. Contact the Shire's planning team to check, especially if your carport is near the street or the boundary.</p>

<h2>How long it takes</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> up to <strong>25 business days</strong>. The Shire issues the Certificate of Design Compliance as part of it.</li>
<li><strong>Certified (BA1):</strong> up to <strong>10 business days</strong>. You get the Certificate of Design Compliance from a private building surveyor first.</li>
</ul>
<p>If the Shire asks for more information, you usually have <strong>21 calendar days</strong> to provide it, or the application may be refused.</p>

<h2>What goes in a BA2 application</h2>
<ul>
<li>BA2 form and fee.</li>
<li>Site plan at 1:200: the carport's size and location, other buildings, distances to boundaries, stormwater, septic tanks and leach drains, ground levels, any cut and fill, and a north point. See <a href="/carport-site-plan">how to draw a carport site plan</a>.</li>
<li>Floor plan and elevations at 1:100, and sections.</li>
<li>Specifications.</li>
<li>Structural engineer's plans for footings, frames, beams and tie-downs, including wind and soil classification.</li>
<li>A BAL assessment if you're in a bushfire prone area.</li>
<li>Registered builder or owner-builder details, which the Shire says aren't needed under $50,000.</li>
<li>The training levy receipt if the work is over $100,000.</li>
</ul>

<h2>After approval</h2>
<p>Your permit lasts <strong>two years</strong>. You can apply to extend it by up to 6 months. The builder must lodge a BA7 notice of completion within <strong>7 days</strong> of finishing.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Capel?",
     "Almost always. Only freestanding structures of 10 m² or less and 2.4 m high or lower are exempt, and any carport attached to another building needs a permit."),
    ("How long does a carport permit take in the Shire of Capel?",
     "Up to 25 business days for an uncertified (BA2) application, or 10 business days for a certified (BA1) one."),
    ("Do I need engineering for a carport in Capel?",
     "Yes. The BA2 checklist asks for structural plans certified by an engineer, including footings, frames and tie-downs."),
    ("How long is a Capel building permit valid?",
     "Two years, and you can apply for an extension of up to 6 months."),
]


def page(S):
    return {"path": "shire-of-capel-carport-rules.html", "published": "2026-12-02", "type": "Council guide", "icon": "pin",
            "card": "Shire of Capel carport rules: when a permit is needed, attached carports, 10 and 25 day timeframes and the full BA2 checklist.",
            "title": "Shire of Capel Carport Rules (2026)",
            "desc": "Shire of Capel carport rules: definition, permit needed for all attached carports, 10 m² exemption, BA1 10 days vs BA2 25 days, BA2 checklist with engineering, and the 2-year permit life.",
            "eyebrow": "Council guide", "h1": "Shire of Capel carport rules", "crumb": "Capel carport rules",
            "answer": "<p>In the Shire of Capel, <strong>any carport attached to another building needs a building permit</strong>. Only freestanding structures of <strong>10 m² or less</strong> and 2.4 m high or lower are exempt. The Shire has <strong>25 business days</strong> for an uncertified application, or 10 for a certified one.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/carport-site-plan", "Carport site plan"), ("/enclose-a-carport", "Enclosing a carport")],
            "sources": [("Carports information sheet (July 2026), Shire of Capel", "https://www.capel.wa.gov.au/Profiles/capel/Assets/ClientData/Document-Centre/Building_Services_Information_Sheets/Carports_-_Information_Sheet.pdf")]}
