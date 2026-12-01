BODY = """
<h2>Plantagenet's tiny home policy</h2>
<p>The Shire of Plantagenet (Mount Barker and surrounds) adopted its <strong>Camping and Temporary Accommodation Permits</strong> policy on <strong>26 August 2025</strong>. It sets out when the Shire will issue a permit to live in a tiny home on wheels on private land.</p>

<h2>What counts as a tiny home on wheels</h2>
<p>Under the policy, it's a home on a wheeled base, <strong>no more than 50 m²</strong>, built from domestic grade materials so it looks like a house, and able to be licensed as a vehicle. Caravans, converted buses and trucks, tents, yurts, camper trailers, park homes and sea containers don't count. See <a href="/tiny-home-vs-caravan">tiny home vs caravan</a>.</p>

<h2>How long you can stay</h2>
<ul>
<li>Up to <strong>24 months</strong> with a Shire permit.</li>
<li>Only <strong>one</strong> tiny home on wheels per property.</li>
</ul>
<p>Work out your timeline with the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>, and see <a href="/renew-tiny-home-approval">renewing a tiny home approval</a> for what happens after.</p>

<h2>What the Shire needs to see</h2>
<ul>
<li>It's placed to reduce bushfire risk and allow evacuation.</li>
<li>It's reached by a 2WD, all-weather driveway or track.</li>
<li>It's licensed as a vehicle (caravan).</li>
<li>It's structurally safe, with services installed or checked by licensed trades.</li>
<li>Its design and build meet the building code and Australian Standards as far as practical.</li>
<li>Drinking water, wastewater and rubbish collection are sorted.</li>
<li>You pay an <strong>annual permit fee</strong>.</li>
</ul>

<h2>Where it can go</h2>
<ul>
<li>Only on land where a house could be approved under the planning scheme.</li>
<li>Within the zone's setbacks or building envelope.</li>
<li>At least <strong>1 m</strong> from a neighbour's boundary and <strong>6 m</strong> from a public reserve.</li>
<li>Not between an existing house and the street, unless approved.</li>
<li>Away from bush and forestry. The permit doesn't allow any clearing.</li>
</ul>

<h2>Rules you must follow</h2>
<ul>
<li>You must have a legal right to be on the property.</li>
<li>The permit is for the named person only. No subletting and no Airbnb or other commercial use.</li>
<li>From <strong>November to April</strong>, no camping on properties without all-weather road access in two directions.</li>
<li>Leave on Extreme or Catastrophic fire danger days, and leave straight away if a bushfire warning covers the property.</li>
<li>Decks, tanks, patios and sheds need their own Shire approvals.</li>
</ul>
<p>The Shire can cancel a permit if you don't follow the conditions.</p>
"""

FAQS = [
    ("Can I live in a tiny home on wheels in Plantagenet?",
     "Yes, with a Shire permit, for up to 24 months. Only one tiny home on wheels is allowed per property."),
    ("Can I rent out my tiny home in Plantagenet?",
     "No. The permit can't be sublet or used for any commercial purpose, including short-term rental."),
    ("How big can a tiny home be in Plantagenet?",
     "Under the policy, a tiny home on wheels is no more than 50 m²."),
    ("Is there a fee for a tiny home permit in Plantagenet?",
     "Yes, the policy requires an annual permit fee. Check the Shire's current fees before you apply."),
]


def page(S):
    return {"path": "shire-of-plantagenet-tiny-homes.html", "published": "2026-12-02", "type": "Council guide", "icon": "pin",
            "card": "Shire of Plantagenet tiny home rules: permits up to 24 months, one per property, siting, bushfire rules and no renting out.",
            "title": "Shire of Plantagenet Tiny Home Rules (2026)",
            "desc": "Shire of Plantagenet tiny home on wheels rules: the August 2025 policy, permits up to 24 months, one per property, 50 m² limit, setbacks, bushfire conditions, annual fee and no short-term letting.",
            "eyebrow": "Council guide", "h1": "Shire of Plantagenet tiny home rules", "crumb": "Plantagenet tiny homes",
            "answer": "<p>In the Shire of Plantagenet you can live in a <strong>tiny home on wheels</strong> for up to <strong>24 months</strong> with a Shire permit. Only one is allowed per property, it must be 50 m² or less and licensed as a vehicle, and you <strong>can't rent it out</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/tiny-home-vs-caravan", "Tiny home vs caravan"), ("/renew-tiny-home-approval", "Renewing a tiny home approval")],
            "sources": [("Camping and Temporary Accommodation Permits policy (adopted 26 Aug 2025), Shire of Plantagenet", "https://www.plantagenet.wa.gov.au/documents/1061/camping-and-temporary-accommodation-permits-policy")]}
