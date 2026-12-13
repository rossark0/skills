# Business Diagnosis For Your Business

For founders who want to know what to fix first.

Tell your agent about your business and it interviews you the way a good consultant would: a few questions at a time, matched to your stage and to how much you know about marketing. It writes what it learns into a Business Sheet, a living file you keep and bring back to every conversation. Then it walks the chain from market to offer to message to channel to measurement, names the first weak link, and gives you up to 3 priorities in order, each with how to measure it, and the next step.

## Install

```bash
npx skills add rossark0/skills --skill rossark-business-diagnosis
```

`npx skills add rossark0/skills` installs all of my skills.

No setup. With web access it also runs a few searches (your competitors, ads that keep running, public reviews, prices) to back the diagnosis with sources.

## Why use it?

Ask an agent "how do I sell more?" and you get a generic plan: post more, run ads, fix your landing page. It doesn't know your price, your margin, your customers or how many hours you have, and it doesn't ask.

This skill asks first, and only what you can answer:

- **Only what you know.** It asks for your numbers, your offer, your resources and your goal. Competitors and public reviews it looks up itself. What only your customers know becomes a script for you to ask them.
- **Material over opinion.** It asks for reviews, DMs, refund reasons and dashboard screenshots, not your guess about the customer. Your guesses go in as hypotheses.
- **The first weak link.** A great headline can't save an offer made for the wrong market. It looks for the earliest broken link, not the loudest problem.
- **Matched to you.** Plain words and one next action for someone starting today. Numbers and trade-offs for someone who runs on metrics.
- **Labels on everything.** Each piece of information is marked FACT, STATED, PATTERN, HYPOTHESIS or ASSUMPTION, and each recommendation says how strong the evidence is. No invented numbers, no brain-chemistry marketing myths.
- **Honest.** If the problem isn't marketing (the product doesn't deliver, the margin doesn't work, there is no market), it says so.
- **It remembers.** The sheet has a version, a date on every number and a change log, so the next conversation starts where this one ended.

## How it works

1. **Find the sheet.** It looks in your attachments, project files, your business folder and connected cloud storage before asking anything.
2. **Triage.** No sheet yet: up to 5 questions on stage, goal, offer, experience and your sector's ad rules.
3. **Go deeper.** Short rounds of 5 to 7 questions on the parts that matter for your goal, each closed with "What I understood" for you to correct.
4. **Diagnose.** The chain link by link, the main bottleneck, a read of your customer, up to 3 priorities, and what is still unknown and how to find out.
5. **Plan.** A 30-day plan when you ask for one or your stage calls for it, with a decision rule for each action.
6. **Save.** The updated Business Sheet, with older versions kept in `history/`.

## Try it

- "my app has users but nobody pays. What's wrong?"
- "where should I focus this month?"
- "I have an idea for a meal-prep service. How do I check if anyone wants it before I build it?"
- "here's my Business Sheet, these are this month's numbers"
- "am I ready to spend more on ads?"

## Works with

The front door of a set of four. It hands off to [rossark-market-research](../rossark-market-research) for customers and competitors, [rossark-offer-design](../rossark-offer-design) for offer and price, and [rossark-conversion-copy](../rossark-conversion-copy) for ads, pages and emails. All four read and update the same Business Sheet.

## Reference

- **[SKILL.md](./SKILL.md)**: The skill. Triage, the question bank, the diagnosis, the checklists for validating an idea and for being ready to scale, the update rules and the Business Sheet template.

Not legal or financial advice. In a regulated sector, check with a professional.
