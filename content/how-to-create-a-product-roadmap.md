Title: How to create a product roadmap
Date: 2026-11-02 16:00
Author: lindsayrgwatt
Category: Technology
Tags: Product Management, Planning
Slug: how-to-create-a-product-roadmap
Status: published

A common product question is "how do I prioritize?" or "how do I build a roadmap?" 

I think there is a *best* way - but it's a loaded issue. It depends entirely on *how* your organization builds product. So let's have a conversation on how to build product and I'll end with a detailed recommended way to build a roadmap.

## The Inputs

Product teams are learning teams. They get signals on what could be done; all signals need to be analyzed for effort and impact. The team lacks the bandwidth to do everything so many signals will be dropped; those that remain become the elusive roadmap.

The first step is to listen for the signals. They come from four main areas:

* **From above:** Your CEO decides that you're entering a new market; another team's project is a company priority and your team must support it, etc.
* **From below:** Frontline workers need something to save or land a customer. Or they tell you that we could raise prices if we build xyz.
* **From inside:** Your telemetry. Metrics, session replay, customer research. What you learn from actually doing work and shipping.
* **From outside:** The market - your competitors, new technologies.

Make sure you're attuned to these signals. Don't worry yet about how to sort them.

## No roadmap until you know your org's rhythm

You can't define your roadmap until you are honest about how work gets done in your organization. Every organization I've ever worked in has rhythms. 

Companies have annual goals. Progress is measured at least monthly and formally every quarter. Product teams work in two week periods. Teams interact daily.

Your roadmap needs to echo the rhythm of your organization or you're not going to be able to deliver on it. Your product team does not exist outside your company; it is deeply embedded in it and depends on the support of other teams to deliver products that customers love and will pay more for.

Almost every product team I've worked with uses quarters and two-week work periods (frequently called sprints). The two week period is a focused time when work gets delivered to customers. At the end of it impact can start to be measured and the team can reflect on what was learned (both about the work delivered and the process of building the work).

## The constraint: only 6 work periods in a quarter

In a quarter there are only 6 of these two-week periods. That's it. Once you prioritize everything you need to be able to slot it into one of these six slots or it isn't going to get done.

Not understanding the six slot constraint is the source of common errors that teams make in the roadmapping process:

1. **Waiting too late in the quarter to launch:** if you wait too late to deliver a feature it won't have the impact you expect. If you deliver a feature on the 89th day of the quarter it won't move a metric. Things that drive impact must come earlier in the quarter.
2. **Doing two complex things at once:** we'll talk about "effort" in a moment but we're going to estimate based on how complex things are. If you put two high complexity items in the same work period you are at risk of blowing up your roadmap (Teams I work with typically use Fibonacci complexity points; rule of thumb is max one 5 point or more item per work period; nothing above 8).
3. **Not managing dependencies:** in any medium or high complexity organization you need support from other teams. If you've slotted your work into these six slots you should be able to figure out where you need help from another team. If they can't deliver what you need before the slot when you need it then you don't have a roadmap.
4. **Not breaking complex work down:** If you have work that will take more than one work period break it down into what can be delivered inside a single work period. Never allow work to spill across a work period boundary. This doesn't mean avoiding hard work rather it means breaking things down into smaller work units.

So your roadmap for the next 90 days should be six two-week periods of named work. Now let's talk about how you fill it with the "right" work.

## Find all the potential work

You need to collect all the signals. Here's how you turn each signal into potential work for the roadmap.

Start with the inside approach. Each product team exists for a reason. You should have at least one metric that matters. This could be a business metric like revenue/churn or a proxy for it e.g., conversion rates, abandon rates, etc. 

What is your metric and where does it need to be 90 days from now? What are the sub-metrics that you need to move in order to get to that target? 

Write down the work that your team thinks would have the biggest impact on getting the sub-metrics to your target level. Estimate the rough size of impact of each of these pieces of work.

Howver, don't spend too long calculating the impact of any individual idea on your metrics; you will be wrong. What matters is the order of magnitude different between things. Is Feature A 2x Feature B or 10x?

And focus on the features that move the sub-metrics (*inputs*): they're the ones you control. If you can move them, you move the target (*outputs*). Great product teams have mental models of how inputs leads to outputs and constantly focus on how to improve those inputs.

Now go to the bottoms-up signal. What are your frontline team members asking for? If you're a Saas company are there customers coming up for renewal who absolutely need something in order to renew? Is there a new customer who needs a certain feature in order to be signed (Unless your contract values are huge, don't build one-off features!)? Does someone in Ops have an idea that could really move one of those input or output metrics?

Now look top-down. Is leadership demanding anything? 

And then look at the market: is there anything you think you need to respond to?

## Triage it

Now you have four lists of potential work. Have someone (typically the engineering manager or a senior engineer) on the team t-shirt size these: small, medium, large and x-large. Rules of thumb: a small or medium can be done in one two-week period, a large takes two and an x-large is more than two.

A good engineer will be able to size these because they'll say "*this new request looks like 'x' and that was a 'large'*" or similar. A good engineer will also be able to tell you how many of these the team can take on at a time (typically no more than two medium in parallel or one large or x-large). A good engineer will also identify any dependencies coming out of this.

Right away a few things will happen. You'll start seeing things that shouldn't go together because they're too risky. You'll also start sensing how much work you have (hint: it's more than 90 days).

## Identify any non-negotiables

The first bit of work to put into the roadmap is anything non-negotiable. This would typically be things like a promise made to land/retain a customer, a commitment made to another team or a feature needed for a committed date (I hate date-driven development as it means committing to a deliverable before the problem is fully understood. However it may reasonably be needed for orgs that generate revenue from conference appearances or events like Christmas; joint marketing releases withs customers/partners also fall here).

Slot these into your six slots and see what you have left. Can you even deliver the non-negotiables or are you already in an untenable situation where you've got three x-larges scheduled for the first slot?

Good product teams have a keen sense of what is non-negotiable - and also negotiate hard to keep this list as short as possible. Be highly skeptical of any "non-negotiable" request.

## Theme & prioritize the remainder

The naive approach to the remainder would be to just prioritize it by impact and work through the list. A better way is to group all of your remaining ideas into themes that are related by customer journey or product area e.g., "Improve onboarding" or "Make search better & faster".

Grouping by theme is important because you get higher throughput when the team focuses on one area. There is a real switching cost for everyone on the product team when you switch features so giving the team meaty work in a single area means better outcomes. Everyone thinks more deeply about the area and builds a better customer experience.

Now take these themes and rank them for effort vs. impact - which ones get you closer to your goals with the least amount of work? If one is really high impact and multiple slots of work try breaking it down into two or more smaller themes.

Now try and put these themes into your remaining slots that aren't filled by non-negotiables. Slot them so that they arrive in time for you to deliver on any metrics you need to move by the end of the quarter.

## Horse trade & finesse

At this point most teams have an uneven roadmap. Some slots might be overflowing and others might be empty. This is where you need to start horse trading. What can be moved up? Moved back? What's the impact to customers/deals/partner teams?

Also: anything "big" at this point deserves extra scrutiny by the technical team. Why do we think we should take on a big task in this time period? Can we break it down to reduce risk? Is it worth doing a spike and actually confirming that we adequately understand the scope of work and complexity? 

My rule of thumb is that anything less than a large doesn't need a spike and, at this stage, an engineer spending an hour to break down a large is probably good enough to confirm that we know the size. I also avoid x-larges like the plague; I do anything I can to break them down into smaller pieces of work.

## The output

Coming out of this exercise you have two things:

* **90 day roadmap:** a six slot window into what your team is aiming to deliver.
* **Post-90 day themes:** the big deliverables that you want to work on but won't land within this quarter. This is your "longer term roadmap".

## How to use your roadmap

Before your quarter starts, take the roadmap and start socializing it. At the every least:

1. Make sure your leadership is roughly aligned with what you're doing and the impact it will have.
2. Make sure that your frontline team is not surprised about any customer. You don't want finger pointing if a renewal or sale doesn't happen.
3. Make sure that partner product teams are aligned on timing. We all hate dependencies and great organizations find a way to manage them. Complex things require cross-team support.
4. Make sure that your marketing teams are informed of your roadmap and also understand that a roadmap is not a promise of the date when features will be delivered (unless you fall into one of the date-driven categories above).

Now you're ready for the quarter to start. And your roadmap will already be out of date. 

This is by design: product teams are learning teams and as you learn you will change what you do. This means you're deviating from your original roadmap.

This is okay as long as you know what you're deviating from and you know explicitly what work you are not going to do. If this work was depended upon by anyone in the list above they had better have agreed to your change (or at least acknowledged it).

This is why the two-week work period is so important. It is the learning period where the team does the work, identifies what additional work needs to be done and then evaluates whether the roadmap needs to change to accommodate it.

When you decide unplanned work is needed, I recommend a brick in, brick out approach. Plan the roadmap to your team's capacity and then have new work displace an equal amount of planned work.

By planning to full capacity you build trust with your partner teams (if you can always take on unplanned work without giving up anything you'll be known as padding your estimates). It will also help you truly understand your throughput and plan better in the next iteration.

I also recommend that every quarter you freeze the roadmap you created and measure your progress against it (e.g., put it in a spreadsheet and then measure the diff vs. plan). This will help the team track all that you delivered, identify what caused deviations and verify that what you deliver has the impact you want.

I also recommend that every 3 periods (6 weeks) the team revisit the roadmap and ask "*are we doing the right set of work vs. our original plan?*" This is also the moment to make sure you are collecting the signals that will drive the work for next quarter.

## Dogfooding it

In case you think I'm just making this up, take a look at the following:

![Product roadmap planner]({static}/images/2026/11/planner.jpeg)

When I ran Product at Parade I used to send every PM a magnetic planner to dogfood exactly the process I described above. We moved to storing everyting in Notion; the planner was the teaching aide to help everyone learn that this was the process we were following.

This process works. I hope you're able to use it to untangle the complex challenge that is product planning.

## FAQs

Some additional context that didn't make it into the above.

### Is the roadmap a delivery date commitment?

Sort of. If you make date-driven commitments they should be honored - but there shouldn't be many of these. For the rest, the roadmap is a rough guide to delivery. As work gets picked up or dropped it's important for the product team to communicate that to other teams.

Common failure modes are 1) when a launch is about two weeks out, not telling marketing when features are coming (and then unfairly complaining that your feature didn't get support) and 2) not telling the front line that customer XYZ isn't going to get their feature (and then being surprised when the frontline escalates to your boss).

### This sounds like a lot of work. Is it?

Sort of. The first time you do it it is a bit painful as you need to conform to this process. But once you get the rolling planning going - every six weeks you're looking out 12 weeks - you'll find that it goes quite quickly. You'll spend substantially more time building and shipping than planning.

### How detailed should we go in planning the small items?

The level of detail you plan will come down to how closely your partner teams trust you. If they trust you (because you deliver planned work and communicate exceptions) then you can get away with writing down a theme like "improve search" and that's enough.

If your partner teams don't trust you then you might have to list out every single ticket that you're going to do as part of each theme.

### Does this work for sprints vs. kanban?

It works for both. Even if you run kanban you should still be thinking in terms of two week periods. Bad kanban is just having a list of defects and letting the team pull whatever they want out of the backlog. That is not customer-centric; it's letting engineers work on whatever problem interests them the most (if you build developer tools or similar where engineers are the customer this might actually work really well).

Good kanban requires someone (usually a product manager) to always make sure that the most important work for a period is on the board and ready to be picked up. The team can't simply do anything, rather they pick up work from a predetermined set of items. The product manager or whomever steers the ship to follow the agreed upon roadmap. The ship moves faster because you don't have all the planning overhead that comes with sprints.

I find that kanban can accomplish 2-3x the amount of stories as sprints if you add in the roadmap discipline described above.

### How does this change in the world of AI?

AI changes a few things:

1. We can do more per two week period.
2. We can analyze more signals.

In practice this means that whoever is responsible for getting work ready for engineers (typically a product manager or product designer) has to do more to feed the machine. That's a topic for another time.

### Does this work with tool XYZ?

Yes. Nothing about this process is specific to a tool. Linear. JIRA. Github Issues. God forbid a spreadsheet. Any of them can be used for this process.

### Does this scale across multiple teams?

Yes. I've seen this work nicely in orgs with up to 10 or so product teams. Larger orgs tend to have more dependencies which adds more risk. When you end up with multiple teams it helps to have a leader stack rank the most important product initiatives across all the teams. That way when slips happen the entire organization has agreed on what project needs to win and can quickly re-allocate resources.