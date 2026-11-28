
BODY = """
<h2>When a shed needs a permit</h2>
<p>The City of Bayswater says you usually don't need a building permit for a shed that is <strong>10 m² or less</strong>, no more than <strong>2.4 m</strong> high and <strong>not attached</strong> to another building. Anything bigger, taller or attached needs one. Even small sheds must still meet the building rules and planning rules. See <a href="/garden-shed-approval">garden shed approval</a>.</p>

<h2>Bayswater's size and height limits</h2>
<p>The City's Residential Development Policy (adopted September 2026) changes some R-Codes rules for outbuildings like sheds. A shed meets the policy if it:</p>
<ul>
<li>is no bigger than <strong>60 m²</strong> or <strong>10%</strong> of your site, whichever is less (counting all your outbuildings together),</li>
<li>has walls no higher than <strong>3.0 m</strong> and a ridge no higher than <strong>4.2 m</strong>,</li>
<li>is not in the front (primary street) setback, and</li>
<li>doesn't cut your open space below what the R-Codes need.</li>
</ul>
<p>Check your numbers with the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Sheds on the boundary</h2>
<p>Under the policy, a shed wall on the boundary that is under <strong>10 m²</strong> in area and under <strong>2.7 m</strong> high doesn't count toward the usual boundary wall limits. For bigger walls, see <a href="/how-close-can-a-shed-be-to-the-fence">how close a shed can be to the fence</a>.</p>

<h2>When the policy doesn't apply</h2>
<p>The policy doesn't cover heritage places or heritage areas, land in a bushfire prone area, or work that needs trees removed. In those cases, and if your shed doesn't meet the rules above, you'll usually need planning (development) approval before the building permit.</p>

<h2>Applying</h2>
<p>Lodge a BA1 if a private building surveyor certifies your plans, or a BA2 if you want the City to check them. The City aims to decide a BA1 in <strong>10 business days</strong> and a BA2 in <strong>25</strong>, counted from the day after you lodge. If the build costs more than $20,000 and you're doing it yourself, you'll need owner-builder approval first. When it's finished, lodge a BA7 notice of completion.</p>

<h2>Already built one?</h2>
<p>Bayswater offers retrospective approval for sheds built without a permit. You can also ask the City for a plan search to see what's already approved. Call 08 9272 0622.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Bayswater?",
     "Not if it's 10 m² or less, 2.4 m high or lower and not attached to another building. Bigger sheds need a building permit."),
    ("How big can a shed be in Bayswater?",
     "Under the City's policy, outbuildings can total up to 60 m² or 10% of the site, whichever is less, with walls up to 3.0 m and a ridge up to 4.2 m."),
    ("Can I put a shed in my front yard in Bayswater?",
     "Not under the policy. Sheds must not sit in the primary street setback. Otherwise you'd usually need planning approval."),
    ("How long does a Bayswater shed permit take?",
     "About 10 business days for a BA1 and 25 business days for a BA2, counted from the day after you lodge."),
]


def page(S):
    return {"path": "city-of-bayswater-shed-rules.html", "published": "2026-11-29", "type": "Council guide", "icon": "pin",
            "card": "City of Bayswater shed rules: the 10 m² exemption, 60 m² or 10% limit, 3 m walls and 4.2 m ridge under the 2026 policy.",
            "title": "City of Bayswater Shed Rules (2026)",
            "desc": "City of Bayswater shed rules: when a shed needs a permit, the 60 m² or 10% size limit, 3.0 m wall and 4.2 m ridge heights from the 2026 Residential Development Policy, boundary walls and retrospective approval.",
            "eyebrow": "Council guide", "h1": "City of Bayswater shed rules", "crumb": "Bayswater shed rules",
            "answer": "<p>In the City of Bayswater, a shed up to <strong>10 m²</strong>, <strong>2.4 m</strong> high and not attached usually doesn't need a permit. Bigger sheds do. The City's 2026 policy allows outbuildings up to <strong>60 m²</strong> or <strong>10%</strong> of your site, with walls up to <strong>3.0 m</strong> and a ridge up to <strong>4.2 m</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/garden-shed-approval", "Garden shed approval"), ("/shed-size-checker", "Shed size checker"), ("/how-close-can-a-shed-be-to-the-fence", "How close can a shed be to the fence")],
            "sources": [("Sheds, pergolas and outdoor structures, City of Bayswater", "https://www.bayswater.wa.gov.au/home-property/renovating-your-home-property/sheds,-pergolas-and-outdoor-structures"),
                        ("Making changes to your property, City of Bayswater", "https://www.bayswater.wa.gov.au/home-and-property/renovating-your-home-or-property/making-changes-to-your-property"),
                        ("Residential Development Policy (adopted 22 Sep 2026), City of Bayswater", "https://www.bayswater.wa.gov.au/online-services/forms-and-publications/policies/2026/residential-development-policy")]}
