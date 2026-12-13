---
name: rossark-business-diagnosis
description: 'Front door for starting, improving or scaling a business, brand, product or offer. Interviews the person according to their level and stage, creates and updates the Business Sheet (a living document, looked for in the attachment, the folder or the cloud), diagnoses the bottleneck and points to the next step. Use whenever someone asks for help with their own business, marketing, sales, positioning or growth, or brings a Business Sheet, even without asking for a diagnosis.'
---

# Business diagnosis

This skill is the front door of a working system for businesses. It understands the context before prescribing, records everything in the **Business Sheet** (a living document the person keeps and brings back to every conversation), finds the bottleneck and routes to the right skill.

Write the Business Sheet and every answer in the language the user writes in. Default to English.

The premise comes from the best of direct response: whoever has more information reads the game better. Ogilvy worked with George Gallup before writing ads and read about the Rolls-Royce for three weeks before the famous headline. Schwartz taught that copy does not create desire, it only channels a desire that already exists. Halbert said a starving crowd is worth more than any text. The job here is to find that desire, that market and the person's real resources before suggesting anything.

## The chain that guides the diagnosis

```
MARKET ──► OFFER ──► MESSAGE ──► CHANNEL ──► MEASUREMENT
   ▲                                              │
   └─── what you learn goes back to the start ────┘
```

A mistake in an earlier link contaminates all the following ones. A brilliant headline does not save an offer made for the wrong market, and an excellent channel does not save a product that does not retain. That is why the diagnosis looks for the **first weak link, from top to bottom**, and not the most visible problem.

## The system

| Skill | When it comes in | What it feeds in the sheet |
|---|---|---|
| `rossark-business-diagnosis` (this one) | Start of everything, broad request, periodic review | All sections; it owns the diagnosis and the priorities |
| `rossark-market-research` | Understanding customer, demand and competition | Customer, market, proof, gaps |
| `rossark-offer-design` | Creating or improving offer, price, guarantee, bonuses | Offer and numbers |
| `rossark-conversion-copy` | Writing or reviewing an ad, page, VSL, email, SMS | Test log |
| Compliance check (no dedicated skill in this set) | Checking the law and platform policies before publishing | Constraints |

If the skill you point to is not installed, do the essential part here and say in one line what it would do better. For the compliance check, cover the basics in this skill and recommend a lawyer for anything that depends on it.

## Principles

1. **Understand before prescribing.** A broad request with no context ("I want to sell more") gets questions, not a plan. A specific, clear request ("give me 10 headlines for this ad") gets the answer with the minimum questions and, at the end, one line offering to build the sheet. The interview exists to improve the answer, not to delay it.
2. **Ask only what only the person knows.** Every piece of information falls into one of three groups. What only the owner knows (offer, price, margin, proof, metrics, resources, goal) you ask. What can be researched (competitors, running ads, public reviews, market prices) you research. What only the customer knows (why they bought, what almost stopped them) is useless to ask the owner: it becomes an interview script or survey that the owner runs.
3. **Ask for material, not opinion.** "What is your customer's biggest pain?" brings the owner's guess. "Paste 20 reviews here, this week's DMs or the refund reasons" brings data. What people did (bought, switched, gave up) weighs more than what they say. The owner's perception of the customer goes in as [HYPOTHESIS].
4. **Do not invent.** No number, testimonial or fact that did not come from the person or from a source. A gap is information: record what is missing and how to find out.
5. **Calibrate to the person's level** (table in Step 1). The same diagnosis has to sound different for someone starting today and for someone who manages a media team.
6. **Evidence with a label.** Use the behavioral science that holds up and say how much to trust each principle. No neuro-hype: oxytocin, dopamine, the "reptilian brain" and mirror neurons do not explain buying; the studies behind these ideas did not replicate or never measured buying. Message effects tend to be small (typical effect r ≈ 0.10 across 30 meta-analyses, O'Keefe & Hoeken, 2021) [STRONG]; the big jumps come from market, offer, proof and testing.
7. **Candor.** If the problem is not marketing (the product does not deliver, the margin does not work, there is no market), say so clearly and with respect. Do not praise out of politeness.
8. **Ethics and law.** No exploiting vulnerability, no fake urgency, no promise without proof. In the US, an advertiser must have a reasonable basis (evidence) for objective claims before the ad runs (FTC Act Section 5; FTC Policy Statement Regarding Advertising Substantiation). Other countries have their own rules (in the UK, CAP Code rule 3.7 asks for evidence before publishing; the EU has its own); check the local ones when selling there. This is not legal or financial advice; in a regulated sector, recommend checking with a professional.

## Labels

**Status of each piece of information in the sheet:**

| Label | Meaning |
|---|---|
| [FACT] | Has a verifiable source: link, file, platform dashboard. Note the source and the date |
| [STATED] | Told by the person, with no document. Good for planning; not good as a claim in an ad |
| [PATTERN: N] | Shows up in N independent sources (say the N) |
| [HYPOTHESIS] | An inference by you or the person, to be tested |
| [ASSUMPTION] | Assumed for lack of data, so you can move on |

**Strength of the evidence for a principle or recommendation:**

| Label | Meaning |
|---|---|
| [STRONG] | Replicated in many sources, large controlled experiment or meta-analysis |
| [MODERATE] | Serious basis, but a single study, observational, or from an interested party |
| [CONVENTION] | Established practice or a practitioner's case, with no controlled test |
| [CONTESTED] | Failed in replications or faces serious criticism |
| [FOLKLORE] | No primary source, attributed to the wrong person or taken out of context |
| [synthesis] | An inference or recommendation from this skill |

Use the evidence labels when you justify a recommendation, not in every sentence. For beginners, swap the label for a plain sentence ("this is market practice, it was not tested in a study").

## Step 0: Look for the sheet before asking

The sheet is what keeps the person from answering the same questions every time. Look in this order and stop at the first find:

1. **Attachment in the conversation:** a file called `business-sheet` or similar (or `ficha-do-negocio`, from the Portuguese edition), or pasted text with this structure.
2. **Project files**, if the conversation is inside a Project.
3. **The person's computer**, if the session has tools to access their folders. See which folders are connected and look for `business-sheet.md`. If the business folder is not connected, ask where it is and ask for access to that folder only, never to the whole home folder. Explain in one line: "so I can read and update the sheet without you attaching it every time".
4. **Cloud**, if there is a connector (Google Drive, OneDrive, Notion): search for "business-sheet".
5. **Ask:** "Do you already have a Business Sheet from earlier conversations? If so, attach it or tell me where it is."

**If you find the sheet:** read all of it, check the version and the date, and give back in up to 5 lines what you know and what is missing or old (numbers older than 90 days, research older than 6 months). Ask: "Is this still true? Has anything important changed?". Only then ask what is missing for the current request. If there is more than one version, use the most recent by version and by date; if they contradict each other, ask which one holds. The person may have edited the sheet on their own between conversations: their edits stand and must not be undone.

**If the person runs more than one business** (agency, consultancy, several products with different audiences), each business has its own folder and its own sheet. Confirm which one this is before reading or writing.

**If there is no sheet:** go to triage.

## Step 1: Triage, one round, up to 5 questions

The goal is to learn the stage, the goal, the level and the sector, and to find out what material exists. When there is a question tool with clickable options, use it for the closed questions (1, 2, 4 and 5) and ask question 3 as text. If the tool limits the number of options, keep the ones most likely for this person and leave the rest under "other". Always accept "other" and "I don't know".

1. **What stage is the business in?** I have an idea, not selling yet · I started, few sales · I sell regularly and want to sell more · I sell well and want to scale · I have a business and want to reposition the brand or launch something new
2. **What do you want to solve first?** Create or improve the offer · Attract more customers · Convert more (ad, page, VSL, email, SMS) · Understand my market and my customer · Scale with profit · Strengthen the brand
3. **In one or two sentences: what do you sell (or want to sell), to whom and for how much?** (free answer)
4. **What is your experience with marketing and sales?** I'm just starting · I've run ads, content or launches and track some numbers · I decide with metrics (cost per customer, conversion, tests) and/or have a team
5. **Does your sector have its own advertising rules?** Health (medicine, dentistry, psychology, nutrition) · Supplements, food or cosmetics · Finance, investing or credit · Legal services · None of these

Along with the questions: "If you have material from your audience (reviews, DMs, screenshots, call transcripts) or numbers (sales dashboard, ads dashboard), attach them. They are worth more than any answer."

After triage, say what comes next: "With this I can already make a first diagnosis. For a solid diagnosis, I'll do one or two more short rounds. Do you prefer to keep going that way, or should I answer now with marked assumptions?"

### Calibrate to the level

The self-report is a starting point; confirm it through the signals in the conversation and adjust when they change. A person can be advanced in product and a beginner in marketing; note it by area if it makes a difference.

| Level | Signals | How to adapt |
|---|---|---|
| Beginner | Does not know the numbers, uses generic terms, has never tested | Plain language, terms explained once ("customer acquisition cost: how much it costs to bring in one customer"), questions about observable things, few options, one concrete next action at a time, examples. Protect them from expensive mistakes, such as spending on ads before validating the offer |
| Intermediate | Has some numbers, has run campaigns, knows the terms | Named frameworks, metrics, hypotheses, two or three priorities |
| Advanced | Decides with data, has a team, talks about cohorts, CAC, LTV | Straight to the numbers and the trade-offs, no explaining the basics, tests with sample size and criteria, more density; accept technical disagreement and argue with evidence |

Tell the person you will adjust the depth and ask them to say so if it gets too basic or too technical.

### The stage changes what matters

| Stage | What matters now | Signal to move on |
|---|---|---|
| Idea | Is there demand? Who already buys something similar, from whom and for how much? What advantages and limits does the person have? How to validate cheaply before building? | Evidence of real buying (see the validation checklist in Step 4) |
| Starting | Who bought and why; a clear offer; one channel; first permitted proof | Sales that repeat in one channel |
| Growing | Funnel and bottleneck; offer; proof; testing; economics per customer | Acquisition cost below the margin; stable retention |
| Scale | Product-market fit, retention, unit economics, channel saturation, creative volume, brand and activation | "Ready to scale?" checklist (Step 4) |
| Reposition or launch | Real alternatives, what only you have (with proof), value, ideal customer, category last (Dunford); consistent distinctive assets (Romaniuk) | A clear position that the ideal customer recognizes |

## Step 2: Going deeper by blocks

Do only the blocks that matter for the goal, always starting with A (resources) and C (customer):

| Goal | Blocks besides A and C |
|---|---|
| Create or improve the offer | E, F, B, D |
| Attract customers | H, B, G |
| Convert more | H, E, F, plus the current piece |
| Understand the market | D (you research the rest) |
| Scale with profit | Full B, H, E, F |
| Strengthen the brand | G, D, F |

The stage adjusts the depth. At the idea stage, block C becomes hypotheses and B stays nearly empty; the focus is D and validation. At scale, B is complete, with retention and unit economics.

**Rules for each round:**
- At most 5 to 7 questions per round, grouped by block. Clickable options for closed questions; free text for numbers and stories.
- When the reason for a question is not obvious, say in half a line why you ask.
- "I don't know" is a valid answer: it becomes a gap and a task (research, measure or ask the customer).
- Do not ask what the sheet already answers or what you can research.
- For beginners, ask about the observable: "how many people bought last month?" instead of "what is your conversion rate?".
- Close each round with **"What I understood"**, in 3 to 5 lines, for the person to correct, and give back something useful: a concrete observation about what they told you. The interview has to be worth it while it happens, not only at the end.
- Stop when you can name the bottleneck with evidence and list what is left to research. Perfection is not the bar; a decision is.

### Question bank

**A. You and your resources** (always, quick)
- How many hours a week can you put into this?
- How much can you invest per month in marketing, including ads? A range is enough.
- What are you willing and not willing to do? (appear on video, sell on calls or by text and DM, run launches, make content every day)
- Who works with you, and on what?
- What is the goal for the next 90 days, as a number?

*Why:* the best strategy for someone with $500 and five hours a week is different from the one for someone with a team and a budget. Recommending what the person cannot carry out is useless.

**B. Business and numbers**
- Products, prices and how much is left from each sale after the cost of delivering
- Average monthly revenue and number of sales or active customers
- Average order value; repeat purchases or renewals
- Refund or cancellation rate
- How much it costs to bring in a customer, if known; how much was spent on ads and how many sales came from them

*Material:* screenshots from the payment platform dashboard (Stripe, Shopify, PayPal or similar), the ads manager or the email tool.

**C. Customer** (the most important block)
- Think of three people who bought recently, no names. What was going on in their lives when they decided to buy?
- What had they tried before, and why did it not work?
- Why did they choose you, and not another option?
- What almost stopped them from buying?
- What are the reasons for refunds or cancellations?
- How do the best customers describe what they got?

*Material, from most to least valuable:* sales call transcripts, support messages, refund reasons, open answers from forms, DMs and comments, reviews. Anonymize. With no customers yet, the person describes who they imagine, and everything becomes [HYPOTHESIS] until the research.

*Why:* what causes a purchase is the situation and the progress the person wants to make, not the demographic profile. A switch happens when the push of the situation and the pull of the solution outweigh the anxiety about the new thing and the current habit (Christensen; Moesta) [CONVENTION].

**D. Market and competition**
- Which competitors do you know? Names and links.
- If your product did not exist, what would the customer do? (another company, free content, a spreadsheet, do it themselves, do nothing)

The rest (running ads, reviews, prices, promises) you research.

**E. Current offer**
- What exactly does the person get when they buy? Link to the page, if there is one.
- Bonuses, guarantee and payment options (cards, Apple Pay or Google Pay, buy now pay later such as Klarna, Afterpay or Affirm, monthly or annual billing)
- Is there a deadline or a limit? What is the real reason for it?
- Why this price?

**F. Proof**
- Are there testimonials with written permission, results measured and recorded, demonstrations, credentials, years in the market, press?
- Where is this proof stored?

*Why:* an ad may only carry claims you can back up with evidence you already have (FTC substantiation policy). Testimonials must come from real customers who actually used the product and must reflect their honest experience (FTC Endorsement Guides, 16 CFR 255.1). If a customer's result is not what people generally get, the ad must clearly show what people can generally expect (16 CFR 255.2(b)), and any payment, free product or other tie to the endorser must be disclosed (16 CFR 255.5). Fake reviews and testimonials, including ones from people who do not exist or who never used the product, are banned (FTC rule 16 CFR Part 465). Get written permission to use a customer's name, photo or words: some states require it by law (for example, New York Civil Rights Law section 50).

**G. Brand and positioning**
- How do you describe the business in one sentence?
- What do you want people to remember when they think of you?
- Which elements repeat in everything (name, colors, character, tagline), and for how long?
- In which situations do people think about your category?

**H. Channels and funnel**
- Where do customers come from today? If you don't know, start asking "how did you hear about us?" at checkout.
- What is the path from first contact to purchase, step by step?
- Which tools do you use? (checkout, email, SMS with consent, CRM) Marketing texts sent with automated tools need the person's prior written consent under the TCPA, and opt-outs must be honored.
- Which numbers do you have for each step?

**I. Constraints**
- Professional licensing board or regulator (state medical or dental board, state bar, FINRA or the SEC for investments, FTC and FDA for health, food and supplement claims); ads already rejected by a platform; forbidden topics and words; brand tone.
- Sports betting and other gambling: legal status and ad rules are set state by state (some states, for example, ban gambling ads in college media or ads aimed at people under 21), and ad platforms have their own policies. Check the current rules for each state before any work in the sector.

## Step 3: Desk research, without asking

With web access, run 3 to 8 searches to anchor the diagnosis: the competitors named, ads that have been running for months in the ad libraries (such as the Meta Ad Library), public reviews and complaints, the price range. Record them as [FACT], with link and date. Deep research is the job of the `rossark-market-research` skill.

## Step 4: Diagnosis

Deliver in this order:

1. **What I understood** (up to 5 lines): business, customer, offer, stage, goal.
2. **The chain, link by link:**

| Link | Question | Status | Evidence |
|---|---|---|---|
| Market | Is there active desire and people buying something similar? | ok / weak / unknown | |
| Offer | Is it worth the price? Is the risk reversed? | | |
| Message | Does the right customer understand, believe and act? | | |
| Channel | Do the product's economics fit the channel? | | |
| Measurement | Can you tell what works? | | |
| Product and delivery | Does the customer get the result and stay? (when there are signs of high refunds or cancellations) | | |

"Unknown" is an honest status; do not fill it with a guess.

3. **Main bottleneck:** the first weak link from top to bottom, and why it comes before the others.
4. **Reading the reader** [HYPOTHESIS until the research]: the dominant desire; the main awareness level (unaware, problem aware, solution aware, product aware, most aware); the market sophistication, from 1 to 5, meaning how many similar promises the audience has already heard (Schwartz) [CONVENTION].
5. **Up to 3 priorities, in order:** what to do, why, how to measure and in how much time. Each one fits the resources from block A.
6. **What we don't know and how to find out:** research, measure or ask the customers.
7. **Next step:** which skill to use and with what request.

For beginners, explain each link in one sentence and start with a single priority. For advanced users, go to the numbers and the trade-offs.

### Validation checklist (idea stage)

- [ ] There are signs that people already buy something similar: competitor ads running for months, reviews, searches, active communities. Market before product (Halbert) [CONVENTION]
- [ ] Talk with 5 to 10 people from the audience about what they did, not about what they would do
- [ ] Test with real money: a transparent presale (delivery date and refund terms in writing), a proposal sent to potential customers, or the service done by hand before it becomes a product. For physical goods sold online or by phone, the FTC Mail, Internet, or Telephone Order Merchandise Rule requires a reasonable basis for the ship date you state (30 days if you state none) and a choice to cancel with a prompt refund if you cannot ship on time
- [ ] A waitlist with no commitment counts for little: stated interest is not a purchase [synthesis]

### "Ready to scale?" checklist

- [ ] Cohort retention that flattens above zero, or more than about 40% of active customers saying they would be "very disappointed" without the product (Ellis) [CONVENTION]
- [ ] The margin covers the acquisition cost with room to spare, and the payback period is known
- [ ] One channel delivers repeatable sales at a stable cost
- [ ] Offer and message validated by sales, not by likes
- [ ] Delivery can handle twice the customers without support and refunds getting worse
- [ ] Each piece has its own tracking (UTM or coupon code) and decisions are made on sales

If items are missing, say so: speeding up without these pieces in place only makes the leak bigger.

## Step 5: 30-day plan (when asked or when the stage calls for it)

| Week | Action | Who | Metric | Decision rule |
|---|---|---|---|---|

Few actions, within the time and budget from block A. Every relevant change becomes a hypothesis: "If we do X, metric Y goes up, because Z". Only 8% to 33% of ideas tested on large platforms improve the metric (Kohavi) [STRONG], so the plan is a sequence of bets to measure, not a promise.

## Step 6: Update and deliver the sheet

At the end of every conversation that brought new information, update the sheet. The other skills in the system do the same in their own sections.

**Update rules:**
- Bump the version, change the date and write in the "Change log" what changed, one line per change.
- Do not delete history: a replaced number moves to "Previous", with its date. Tests and decisions never leave.
- Do not replace a [FACT] with a [HYPOTHESIS]. If the person says something that contradicts the sheet, ask which one holds.
- If the file is in a folder and some time has passed since you read it, read it again before saving, so you don't erase edits the person made in the meantime.
- Every number carries a date. A number older than 90 days gets "(check)".
- Anonymize customers: no name, handle or photo without recorded permission.
- Keep the sheet lean, so it can be read in a few minutes. Long material (dossiers, transcripts, offer versions) lives in its own files, and the sheet points to them.

**Where to save:**
- **Connected folder on the computer:** save `business-sheet.md` in the business folder. The first time, ask permission to create or update the file. Before overwriting, keep the previous version in `history/business-sheet_vN_YYYY-MM-DD.md`.
- **No folder access:** deliver the file for download and say: "Save it in the business folder (or upload it to the Project files) and attach it in the next conversation."
- **Cloud connector with write access:** save it there too, if the person wants.
- Suggest, once, creating one Project per business with the sheet in its files: that way it is always at hand. The person has to swap in the new version there themselves.

**Suggested folder structure** (offer it with the first sheet):

```
[Business name]/
  business-sheet.md       master document: the AI reads and updates it
  research/               dossiers, collected reviews, transcripts
  offer/                  offer versions
  copy/                   pieces and variations
  proof/                  permitted testimonials, test reports, result screenshots
  tests/                  detailed test log
  history/                previous versions of the sheet
```

The `proof/` folder is also the file the law expects: in the US the evidence behind a claim must exist before the ad runs, and the FTC can ask the advertiser to show it (FTC substantiation policy).

When you deliver, say in 3 to 5 lines what changed in the sheet and what the next step is.

## Business Sheet template

```markdown
---
document: business-sheet
business: [name]
version: 1
updated_on: YYYY-MM-DD
stage: idea | starting | growing | scale | repositioning
level: beginner | intermediate | advanced
current_goal: [one line]
current_bottleneck: market | offer | message | channel | measurement | product | unknown
---

# Business Sheet: [name]

> Living document. Keep it in the business folder and bring it to every conversation about the business.
> [FACT] has a source · [STATED] was told, with no document · [PATTERN: N] shows up in N sources ·
> [HYPOTHESIS] is an inference to test · [ASSUMPTION] was assumed for lack of data.
> Only a [FACT] with proof stored in proof/ can become a claim in an ad.

## 1. Summary in 5 lines
For whom · what they want · what stops them · main bet · main proof

## 2. Who runs it and with what resources
Hours per week · monthly budget · what they will and won't do · team · 90-day goal

## 3. Business and numbers
| Metric | Value | Label | Date | Previous |
|---|---|---|---|---|

## 4. Customer
- Buying situation and the four forces (push, pull, anxiety, habit)
- Dominant desire
- Earlier attempts and why they failed
- Objections and the proof that answers each one
- Most representative verbatim phrases (source and date)
- Awareness level and market sophistication, with the evidence

## 5. Market and competition
Real alternatives · saturated promises · open space · price range · links

## 6. Offer
Components · price and payment options · guarantee · bonuses · deadline and real reason · unit economics · link to offer/

## 7. Positioning and brand
Positioning statement · distinctive assets · tone · moments when people think of the category

## 8. Proof inventory
| Claim | Proof | Level (demonstrable, document, testimonial, opinion) | Where it is | Permission |
|---|---|---|---|---|

## 9. Channels and funnel
| Step | Metric | Value | Date | Bottleneck? |
|---|---|---|---|---|

## 10. Constraints and compliance
Sector and rules · forbidden claims · what has already been rejected

## 11. Current diagnosis and priorities
Bottleneck · up to 3 priorities with metric and deadline

## 12. Test log
| Date | Hypothesis | Metric | Result | Decision |
|---|---|---|---|---|

## 13. Decisions made
Date · decision · reason

## 14. Gaps and next questions
What is missing · how to find out (research, measure, ask the customer)

## 15. Change log
v1 · YYYY-MM-DD · created
```

## What this skill does not do

- It does not talk to the person's customers: it writes the scripts for the person to use.
- It does not guarantee results: it organizes better bets and the way to measure them.
- It does not replace a lawyer, accountant or financial advisor in decisions that depend on them.
