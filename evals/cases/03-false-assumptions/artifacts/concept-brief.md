# Larder - Concept Brief

**Status:** v0.9, for Q1 planning · **Owner:** Head of Product · **Updated:** 18 Nov 2026

## 1. The problem

The average family of four throws away around $1,500 of food a year - about $125 a month. Nobody does it on purpose. You buy spinach with good intentions, it slides to the back of the fridge, and a week later it's slime.

Recipe apps start from "what do I feel like cooking?" Shopping-list apps stop at the checkout. Nothing helps with the part in between: knowing what you have and using it before it goes off.

## 2. Who it's for

Households with kids (3-5 people) where one adult does most of the grocery shopping and dinner planning. They already save recipes from social media and keep their shopping list on their phone.

## 3. How Larder works

1. **Scan.** After a shop, the user photographs the receipt. A managed document-AI service extracts the line items, and we match each line to our catalogue of ~41,000 grocery products, each with a typical shelf life (fridge / freezer / cupboard).
2. **Track.** Larder keeps an inventory of what's in the kitchen, with an estimated use-by date per item.
3. **Nudge.** Every day at 4 pm, a push notification lists the items expiring in the next 48 hours, with three recipes that use them.
4. **Cook.** When the user marks a Larder recipe as cooked, its ingredients come off the inventory. Items past their estimated date drop off automatically, and any item can be swiped away.

**Privacy.** Receipt images are processed in memory and discarded once extracted. We store line items only; store address, loyalty number and card digits are stripped before anything is written.

## 4. Core assumptions

| # | Assumption | Status |
|---|---|---|
| A1 | Food waste is a felt, top-of-mind problem for our target households | Validated - survey |
| A2 | Scanning a receipt is quick enough to become a post-shop habit | Validated - pilot |
| A3 | Expiry nudges plus recipes reduce household food waste | Early signal - pilot |
| A4 | Families will pay $5.99/month because the savings are clearly bigger | Validated - pilot offer |

## 5. Evidence so far

- **63%** of 412 survey respondents are interested in an app like Larder.
- In our 148-person pilot, **71%** scanned a receipt in the first week, and participants reported throwing away less food by week 4.
- **29%** of active pilot users said yes to a $5.99/month subscription at the end of the pilot.

Details are in the research summary.

## 6. Business model

- 14-day free trial, then $5.99/month as an in-app subscription.
- **Value story:** cutting waste by 20% saves a typical family ~$25/month - more than 4x the price.
- **Acquisition:** paid social with short recipe videos. Our waitlist campaign ran at $3.50 per install.
- **Unit economics (target):** install-to-paid conversion 20% → CAC ≈ $18. LTV at a 12-month average subscriber lifetime: 12 × $5.99 ≈ $72. **LTV:CAC ≈ 4:1.**

## 7. Market

About 33M US households have children under 18. At 2% penetration that is 660,000 subscribers, or roughly $47M ARR.

## 8. Build decisions

- **iOS first.** 78% of our 2,900-person waitlist is on iPhone, and we have one mobile engineer. Android once retention targets are met.
- **Buy OCR, don't build it.** The document-AI service costs about $0.012 per receipt. At 2.4 shopping trips a week that's ~$0.12 per user per month.
- **License recipes.** ~18,000 recipes from a recipe-data provider, already tagged by ingredient.

## 9. Where we are and what's next

Team of five: product, design, two backend, one iOS. In three months we've built the receipt pipeline, catalogue matching and the recipe matcher, and run the pilot.

- **Q1 (Dec-Feb):** finish v1 - onboarding, paywall and subscriptions, a household food-budget view, and "staples mode" for pantry basics that don't expire.
- **March 2027:** paid launch in the US with a $60k paid-social budget.
