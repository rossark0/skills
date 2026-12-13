---
name: rossark-offer-design
description: 'Creates and improves offers and prices with method and evidence: desired result, obstacles turned into components, bonuses, guarantee, real deadline, offer ladder, unit economics and price display that follows US rules (cards, buy now pay later, subscriptions, free trials, fees and shipping). Use when the person wants to create or review an offer, price, plans, guarantee, bonuses, launch, upsell or subscription, or when the offer is not selling, even without saying "offer".'
---

# Offer design

The offer is everything the buyer gets, pays, risks and has to do. Halbert and Hormozi sum up the order of importance: a hungry market comes before the strength of the offer, which comes before persuasion skill [CONVENTION]. The evidence points the same way. Wording choices have a small typical effect (r ≈ 0.10 across 30 meta-analyses, O'Keefe & Hoeken, 2021) [STRONG]. The big effects show up when what the buyer pays, risks or has to do changes: at StubHub, showing fees only at the end raised spending by about 21% [STRONG as an effect; for event tickets the FTC has banned this practice in the US since May 2025, and California bans it for most goods and services], and easier returns raise purchases more than they raise returns (meta-analysis of 21 papers, Janakiraman and colleagues, 2016) [STRONG in direction]. A good offer makes everything else easier; a weak offer cannot be saved by the copy.

Write the Offer Sheet and every answer in the language the user writes in. Default to English.

## Context: the Business Sheet

This skill is part of a system that keeps context in `business-sheet.md`. Before asking anything, look for the sheet in this order: attachment in the conversation → Project files → the business folder on the person's computer, if the session can access folders (if the folder is not connected, ask for access to that folder only) → cloud connector → ask whether it exists. Also look for earlier versions of the offer in `offer/`.

- **With a sheet:** use sections 2 (resources), 3 (numbers), 4 (customer), 5 (market), 6 (offer), 8 (proof) and 10 (constraints), and ask only what is missing.
- **No sheet and a broad request:** suggest starting with the `rossark-business-diagnosis` skill, or ask the questions in the next section here.
- **No customer research:** say that the offer will be built on hypotheses. The minimum is real phrases from the audience, their objections, their alternatives and the prices being charged. Ask for the raw material, research competitors' offers or recommend the `rossark-market-research` skill (its Research Dossier), and mark what is an assumption.

When you finish, save the Offer Sheet in `offer/offer-vN.md`, update sections 6 (offer), 3 (unit economics), 12 (tests) and 14 (gaps) of the Business Sheet and its change log. Save in the connected folder (ask permission the first time and keep the previous version of the sheet in `history/`) or deliver the files for download.

## Questions for this skill

Only what is missing, in one round of up to 7, with clickable options when the tool exists:

- What do you deliver (or want to deliver), in what format, and how much does it cost you to deliver to each customer, in time and in money?
- What result does the customer want, in their own words? How soon do they expect to see the first sign of it?
- What would the customer do if they did not buy from you, and what does that cost them?
- What proof do you have that the result happens?
- How many customers can you serve per month without quality dropping?
- How will the customer pay (card, Apple Pay or Google Pay, buy now pay later, one-time or subscription, monthly or annual) and through which channel will you sell?
- Does your industry have its own advertising rules?

For beginners, swap terms for observable questions ("on average, how much do you spend to serve one customer?") and explain each concept once, with an example.

## Rules

1. **Every component answers a real obstacle or objection.** A component with no obstacle is dead weight: giving too much and charging too little is one of the typical pricing failures (Ramanujam & Tacke) [CONVENTION].
2. **Every scarcity claim, deadline and reference price is real and has a reason.** "Was $X, now $Y" with a price you never really charged is deceptive under the FTC Guides Against Deceptive Pricing (16 CFR 233.1) and many state laws; a timer that restarts and permanent "last spots" are deceptive advertising under Section 5 of the FTC Act (the law that bans unfair or deceptive practices). The FTC's 2022 dark patterns report names fake countdown timers.
3. **An advertised value is a claim.** "A $997 bonus" only with a provable basis (sold separately at that price, or a documented market price for comparable items); with no basis, describe what the bonus solves. The FTC expects a reasonable basis for every objective claim before the ad runs (FTC Policy Statement on Advertising Substantiation; for value comparisons, 16 CFR 233.2).
4. **The guarantee goes beyond what the law and the market already give**, and its conditions are reachable.
5. **The math works:** the offer pays for customer acquisition in the chosen channel.
6. **The price is displayed the way the rules require** (checklist in Step 10).
7. **Do not invent proof,** numbers, testimonials or "X students". Fake reviews and testimonials are banned by the FTC rule on consumer reviews (16 CFR Part 465, in force since October 2024). Where proof is missing, write `[PROOF NEEDED: what to collect]`.
8. **Label the evidence.** Hormozi, Halbert and Abraham are practitioner method [CONVENTION]: useful for organizing, not science.

## Process

### Step 1: desired result and for whom

Pick a segment defined by the buying situation, not only by age and income: what causes the purchase is the circumstance and the progress the person wants to make (Christensen) [CONVENTION]. Start narrow to get it right: Superhuman raised its product-market fit score from 22% to 33% just by narrowing the audience, before changing the product [CONVENTION]. Widen the reach later.

Write the base sentence: **"For [who, in what situation] who wants [result, in their words] without [what they fear or hate most]."**

### Step 2: value diagnosis

Use Hormozi's value equation as a lens [CONVENTION]:

```
perceived value = (dream outcome × perceived likelihood of achieving it)
                  ÷ (time until the result × effort and sacrifice)
```

Score each factor of the current offer or draft from 0 to 3 and find the weakest lever:

| Factor | How to move it |
|---|---|
| Result | Concrete, specific, in the customer's words |
| Perceived likelihood | Early proof, cases that look like the reader, mechanism explained, guarantee, support along the way |
| Time | A quick win in the first days, guided onboarding, "done for you" |
| Effort | Ready-made templates, implementation done for them, fewer steps, support |

It is usually cheaper and safer to cut time and effort than to raise the promise [synthesis]. A bigger promise needs bigger proof, raises the legal risk and sounds like everyone else in a crowded market.

### Step 3: obstacles become components

Hormozi's "Grand Slam Offer" method [CONVENTION]:

1. **List every obstacle** along the journey: deciding to buy (trust, price, "this is not for me"), starting (setting up, learning, finding time), sticking with it (motivation, doubts, getting stuck), getting the result (technique, common mistakes) and keeping it (relapse). Include the objections and past attempts the research found.
2. **Turn each obstacle into a solution,** written the way the customer would say it: "how do I get [X] without [Y]".
3. **Choose the delivery vehicle** for each solution: one-on-one, group, done for you, template or tool, software, content, support, community.
4. **Rate** the value to the customer and the cost to deliver (high, medium, low), and whether it scales.
5. **Cut and stack:** keep what is high value and low cost; cut what costs a lot and few people value; respect real capacity.

| Obstacle | Solution | Vehicle | Value | Cost | Keep? |
|---|---|---|---|---|---|

**Example** [synthesis], a booking app for salons:

| Obstacle | Component |
|---|---|
| "Moving my calendar over is a hassle" | Our team does the import |
| "My clients won't use it" | Ready-made messages to send them |
| "What if it doesn't work?" | Conditional guarantee: if no-shows don't drop after you turn on reminders, we refund you |

### Step 4: price

Follow the order: process first, then tactics (Ramanujam & Tacke) [CONVENTION].

1. **Find willingness to pay before setting the price.** In interviews, or with Van Westendorp's four questions as a starting point: "At what price would it be so expensive that you would not buy it?", "At what price would you start to find it expensive but still consider it?", "At what price would it be a bargain?", "At what price would it be so cheap that you would doubt the quality?". The method ignores competitors and works poorly for radical innovations.
2. **Anchor on real value:** the cost of the customer's alternatives and the cost of not solving the problem. Anchoring is one of the most replicated effects, but its size on price is unstable [STRONG as a phenomenon]. The anchor has to be true.
3. **Design packages around segments.** Highlight a recommended plan and say why: default options move choices (d = 0.68 across 58 studies, stronger when the default looks like a recommendation) [STRONG], although at real-world scale the effect is much smaller. Never pre-check a paid add-on: the FTC lists pre-checked boxes among the dark patterns it targets.
4. **Only then, tactics:**
   - A price ending in 9 raised demand in a retail catalog ($49 sold more than $44 and $54) [STRONG/MODERATE, mass retail]. Avoid it for premium products, because the 9 signals a discount [synthesis].
   - Per-day pricing works for small amounts ("$5 a day" got 29.9% sign-ups versus 7.1% for "$150 a month") [STRONG for small amounts]. It reverses at high amounts, and more people quit in the first month: track cancellations.
   - "Fewer options sell more" is not a rule (d = 0.02) [CONTESTED]. Overload shows up with complex options, hard decisions and time pressure; a complex pricing table with a timer is the worst combination.
   - The decoy option only worked with numeric attributes; with products people had tried, none of 27 studies showed an effect [CONTESTED].
   - "Free" attracts, but in a 2026 field study more people took it and each took less [MODERATE]. Test free against a token price.
5. **Check the fit with the channel.** A low ticket does not pay for an expensive channel, such as a salesperson or competitive paid media; and there is a "dead zone" between the price of self-service and the price that pays for a salesperson (Thiel; Balfour) [CONVENTION].

**Payment in the US** [synthesis]: offer cards plus Apple Pay and Google Pay, since wallets save typing the card number on mobile. For higher tickets, buy now pay later (Klarna, Afterpay, Affirm) splits the price into payments; show the full price next to the payment amount, and do not push the longest plan as the default. For subscriptions, offer monthly and annual, and say plainly what is charged today and how often ("$8/month, billed $96 once a year"). Sales tax is normally added at checkout in the US; show an estimate as early as you can.

### Step 5: risk reversal

- **In the US there is no general legal right to return.** The store's own policy decides, with narrow exceptions: the FTC Cooling-Off Rule gives 3 days to cancel only for sales at the buyer's home, workplace or dorm ($25 or more) or at a seller's temporary location such as a hotel or fair ($130 or more). Some states set rules on showing the policy: New York requires stores and online retailers to post their refund policy, and if none is posted, returns must be accepted within 30 days; California requires stores that do not give a full refund within 7 days to post their policy. So a clear guarantee is a real differentiator in the US, as long as it is honored exactly as stated. In the EU, a 14-day right to withdraw from online purchases is already law, so 14 days is no differentiator there.
- **What moves people is what goes further:** a longer period, a no-questions-asked refund, the refund steps shown near the buy button. More lenient return policies raise purchases more than they raise returns, and longer periods can even reduce returns (Janakiraman and colleagues, 2016) [STRONG in direction]; guarantees raise purchase intent and willingness to pay (Suwelack and colleagues, 2011) [MODERATE].
- **Types:** extended unconditional (30, 60, 90 days); conditional ("if you do X and don't get Y, we refund you"); performance (refund plus something extra); service ("we keep going until you reach Z"). The condition must be clear, measurable and reachable; an impossible condition turns the guarantee into deceptive advertising. The FTC reads "satisfaction guaranteed" or "money-back guarantee" as a full refund for any reason, so state every condition next to the promise.
- **Read refunds as data:** if a generous guarantee brings many requests, the problem is in the delivery, not the guarantee.

### Step 6: bonuses and reasons

- **Bonuses instead of discounts** [CONVENTION: Halbert, Hormozi]. Each bonus solves an obstacle or answers an objection; the best ones speed up the first result or cut the effort.
- **A real reason for everything:** for the price, the deadline and the promotion (Halbert) [CONVENTION]. The reason works because it answers a doubt, not because of the word "because": the classic photocopier study did not replicate well [CONTESTED as a magic word].

### Step 7: scarcity and urgency, real only

The effect is modest (δ = 0.31 on purchase intent, with few effects measured on real behavior) and depends on the product (Barton, Zlatevska & Oppewal, 2022) [MODERATE]:

| Product type | Supply scarcity ("50 spots") | Demand scarcity ("lots of people buying") |
|---|---|---|
| Experiences (live courses, coaching, events) | Works (0.60) | Weak (0.21) |
| High involvement | Works (0.50) | Not significant |
| Utilitarian (apps, SaaS, tools) | Does not work (−0.02) | Works (0.41) |

Use real capacity ("50 spots, because I onboard every student myself") or real demand, close at the announced time and charge full price afterward. A countdown that is not tied to a real end is deceptive (FTC Act, Section 5).

### Step 8: name and promise

The name says the result, for whom and, when true, the time frame or the mechanism. The promise is qualified and likely: "can cut X by up to Y, if you do Z" persuades more and holds up better than "ends X" [CONVENTION: Bencivenga]. Cut "revolutionary", "guaranteed" and any promise without stored proof. Income and earnings claims need special care: the FTC has warned businesses that presenting results as typical when they are not is deceptive, and "results not typical" does not fix it (FTC Notice of Penalty Offenses on money-making opportunities, 2021).

### Step 9: unit economics and offer ladder

When there are numbers, do the math with code and show the arithmetic:

- **Contribution margin per sale** = net price (after payment fees, taxes and commissions) − cost to deliver.
- **Customer acquisition cost (CAC)** = spend to acquire ÷ new customers in the period. Quick estimate for ads: cost per click ÷ click-to-sale conversion rate.
- **Maximum acceptable CAC** = the margin the customer brings within the payback period the cash flow can handle.
- **Payback period** = CAC ÷ monthly margin per customer.
- **Practitioner rule for scaling on your own cash:** gross profit in the first 30 days should be more than twice the sum of CAC and the cost to deliver (Hormozi, *$100M Money Models*) [CONVENTION].

**Offer ladder** [CONVENTION: Hormozi]: attraction (a cheap or free entry that solves a small, real problem) → core offer → upsell (the next problem after the result) → downsell (a smaller version for those who turned down the price) → continuity (a subscription tied to an ongoing result). Each step has value on its own, nothing is pre-checked, and every recurring charge is clear.

### Step 10: price display in the US

Check before delivering:

- [ ] The price the buyer will actually pay is shown clearly, next to the product description, not hidden in fine print or behind a click
- [ ] Installments and buy now pay later always shown with the full price, the number of payments, each payment and any interest or fees; never only "4 payments of $25". Interest-free plans of four or fewer payments usually fall outside the Truth in Lending Act; for plans with interest or more than four payments, an ad that states a payment amount or the number of payments must also state the down payment, the repayment terms and the APR (Regulation Z, 12 CFR 1026.24(d))
- [ ] A discount for one payment method, or a card surcharge, shown where the price appears, not only at checkout. Card surcharges are capped by card-network rules (Visa: 3% at most) and banned in some states, such as Connecticut and Massachusetts
- [ ] Mandatory fees included in the advertised price. Required by the FTC fees rule for live-event tickets and short-term lodging (16 CFR Part 464, since May 2025) and by California for most goods and services (SB 478, since July 2024; government taxes and reasonable shipping may be added later). Elsewhere the FTC treats hidden mandatory fees as possible deception under Section 5, and several other states have their own laws. Shipping and taxes visible early. Extra costs are the #1 reason for cart abandonment (40%, Baymard, self-reported) [MODERATE]
- [ ] Nothing pre-checked: insurance, donation, subscription or paid add-on (FTC dark patterns report, 2022; for subscriptions, ROSCA requires express informed consent; reading every pre-checked add-on as deceptive is a legal inference)
- [ ] Free trial or subscription: before asking for card details, say when billing starts, how much, that it renews automatically and how to cancel; get express consent; offer a simple way to cancel (ROSCA, 15 U.S.C. 8403). State automatic-renewal laws add more: California (amended, from July 1, 2025) requires express affirmative consent, cancellation through the same channel used to sign up, and a yearly reminder. Google Ads, since October 2025, rejects ads that promote a free trial without stating its length and the automatic charge at the end. The FTC's 2024 "click-to-cancel" rule was struck down by the 8th Circuit in July 2025 and is not in force; the FTC restarted rulemaking in March 2026, so check the current status
- [ ] "Free" only when there is truly no cost; every condition stated clearly at the start; the price of the paid item not raised to cover it (FTC Guide on the use of "free", 16 CFR Part 251)
- [ ] Reference price ("was") actually charged, openly and in good faith, for a reasonably long period, with records kept (16 CFR 233.1)
- [ ] What you advertise, you deliver: bonuses, deadlines and prices. An offer you do not intend to honor is bait advertising (16 CFR Part 238) and deception under Section 5
- [ ] Shipping and preorders: a shipping time you have a reasonable basis to meet, or 30 days if you state none; if you cannot ship on time, notify the buyer and offer to cancel with a prompt refund (FTC Mail, Internet or Telephone Order Merchandise Rule, 16 CFR Part 435). For digital products and services, put the delivery date and the refund condition in writing
- [ ] Written warranty on a physical consumer product: not required, but if you offer one, the Magnuson-Moss Warranty Act applies (title it "full" or "limited" above $10; terms available before the sale above $15). It does not cover services
- [ ] Refund policy posted where the state requires it (for example, New York: near the item or before billing information)

**Outside the US:** the UK and the EU have their own, often stricter, rules. Examples: the EU 14-day right of withdrawal for online and off-premises sales, the EU ban on pre-ticked boxes for extra payments, the EU rule that a "was" price must be the lowest price of the previous 30 days, and the UK ban on drip pricing and fake reviews since April 2025 (DMCC Act). Check them before selling there.

**Industries with their own rules:** health claims for any health product generally need randomized controlled human trials (FTC Health Products Compliance Guidance, 2022), and the FDA has its own rules for food, supplements, drugs and devices; lawyers follow state bar rules based on ABA Model Rule 7.1, which bans false or misleading communication about their services, and some states, such as California, treat a guaranteed result as misleading; psychologists may not solicit testimonials from current therapy clients (APA Ethics Code 5.05), and state licensing boards add their own rules for health professionals; investment advisers and broker-dealers follow SEC and FINRA advertising rules, which limit performance claims and projections, and these rules changed in 2026, so never promise returns; sports betting and gambling ads are regulated state by state. Rules change: check the current ones with a lawyer before publishing. This is not legal advice.

### Step 11: testing the offer

- Test big levers (guarantee, bonuses, price, plan structure, ladder), not commas.
- Decide by revenue per visitor, conversion, 30-day refunds and CAC; never by clicks or likes.
- Set the minimum effect that matters and the sample size beforehand. Only 8% to 33% of ideas tested on large platforms improve the metric (Kohavi) [STRONG]; a result that looks too good is almost always an error, so replicate before scaling.
- With little traffic: present different versions in sales conversations and log the objections, run a presale, or alternate by period knowing that the comparison is weak [synthesis].
- Hypothesis format: "If we change [X] to [Y], [metric] will rise, because [evidence]." Log it in section 12 of the Business Sheet.

## Output: the Offer Sheet

In the conversation, deliver the summary, the three highest-impact changes and the open items. The full document goes in `offer/offer-vN.md`:

```markdown
# Offer: [name] · v[N] · YYYY-MM-DD

For whom: [situation] · Promised result (qualified): [...] · Mechanism: [...]

## Value diagnosis
Result _/3 · Likelihood _/3 · Time _/3 · Effort _/3 · Main lever: [...]

## Components
| Obstacle | Component | Vehicle | Value | Cost |

## Bonuses
Each with the obstacle it solves and the basis for any advertised value

## Price and payment
Full price · payment plans or BNPL (number, amount, total, interest or fees) · monthly vs annual · fees, shipping and tax shown · recommended plan and why

## Guarantee
Type · period · conditions · refund steps

## Deadline or limit
What · real reason · end date

## Unit economics
Margin · maximum CAC · payback period · math

## Offer ladder

## Proof needed
[PROOF NEEDED: ...] for every claim without stored proof

## Compliance risks

## Test hypotheses

## What changed since the previous version
```

When the person comes back with results, compare with the previous version, record what was learned and produce the next version. Never delete versions: they are the record of what worked.

## Strength of evidence

| Label | Meaning |
|---|---|
| [STRONG] | Replicated across many sources, a large controlled experiment or a meta-analysis |
| [MODERATE] | A serious basis, but a single study, observational, or from an interested party |
| [CONVENTION] | Established practice or a practitioner's case, with no controlled test |
| [CONTESTED] | Failed in replications or faces substantial criticism |
| [FOLKLORE] | No primary source, attributed to the wrong person or taken out of context |
| [synthesis] | An inference or recommendation from this skill |
