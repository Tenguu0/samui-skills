---
name: meta-ads-algorithm
description: Meta Ads algorithm playbook (Andromeda, GEM, Advantage+, Conversions API) from the Ryze AI briefing "How to trick the Meta Ads algorithm". Use when planning, writing, or running Meta/Facebook/Instagram ads — paid or organic — and when advising on ad creative, targeting, budgets, and measurement. Source document: 4-page briefing, sources Meta Q3 2025–Q3 2026 earnings, Meta Engineering blog (Andromeda, GEM, sequence learning), Meta for Developers, Meta newsroom, FTC, European Commission, TechCrunch, 404 Media, Adjust, IAPP.
---

# Meta Ads Algorithm Playbook

Core shift: the creative picks the audience now, not the targeting settings. Every rule below follows from that.

## 1. Target with creative content, not audience settings
- Andromeda matches what's inside each ad to people, cutting tens of millions of ads to a few thousand per person.
- A testimonial from a busy mom, a demo for a gym owner, and a joke for Gen Z each find a different audience on their own.
- Meta's 2025 guidance: launch clearly different concepts. Ten near-identical versions read as one idea flagged "Creative limited".
- Launch 5–10 concepts that differ in angle, person on camera, and format — then let delivery show you who buys.

## 2. Send purchases from your server (Conversions API + pixel)
- Only ~35% of iPhone users allow app tracking, so a pixel-only account sees just part of its sales.
- Run Conversions API next to the pixel: Meta measured 13% lower cost per result with both.
- Send hashed email and phone with every event so Meta can match each sale to a real account.
- Meta now offers one-click Conversions API setup — no developer needed.

## 3. Optimize for the sale or qualified lead
- Meta's models learn from the event you pick: a page-view campaign brings more page viewers.
- The 8-event limit from the iOS 14 era is gone — send every funnel step, including when a lead becomes a customer.
- Health and wellness brands lost Purchase and Lead events in 2025, so they optimize to a custom event like a booked call.

## 4. Delete your interest hacks
- Meta removed detailed-targeting exclusions in January 2025 after a test showed 22.6% lower cost per conversion without them.
- Ad sets using retired interests stopped delivering on January 15, 2026.
- Meta claims 7% cheaper website conversions with Advantage+ audience — but test lead-gen carefully, where lead quality often drops.

## 5. Let Advantage+ run, steer it through events and creatives
- Advantage+ is on by default for sales, app, and lead campaigns; advertisers spend over $75B a year through it.
- Meta reports 14% lower cost per lead for Advantage+ lead campaigns.
- You can no longer create the old Advantage+ shopping and app campaigns through the API — rebuild on the new setup.

## 6. Write each ad for one specific buyer (GEM model)
- Meta's GEM model reads thousands of each person's past views, clicks, and purchases in order.
- Meta reports +18.9% conversions and +12% click-through from GEM across its apps.
- Since mid-2026 a generative recommender weighs the ad's content and the viewer's taste together: +15.7% Facebook conversions in Q2.
- An ad that names a clear situation ("for nurses on night shifts") gives the model a sharper match than a generic one.

## 7. Say what the ad is about in the first seconds
- Every public Instagram Reel and Feed post is now read by an LLM for topic and tone.
- Clear spoken words, on-screen text, and the product in frame tell Meta who the ad is for.
- Vague, artsy creatives give the model less to match on and usually reach the wrong people.

## 8. Run creator partnership ads (fastest-growing format)
- Partnership ads grew from a $10B run rate in Q1 2026 to over $15B in Q3, up 97% in a year.
- An ad posted from a creator's handle reaches the people who already trust that creator.
- Reels ads ran at over $50B a year by Q3 2025 — make vertical video your default format.

## 9. Use Meta's AI to multiply winners, keep new ideas in-house
- Nearly 10 million advertisers used Meta's generative AI creative tools in Q3 2026.
- Video generation lifted conversion rates by over 3% in Meta's tests and turns one product photo into a video.
- Use it for sizes, backgrounds, and video versions of a proven winner; write the new concepts yourself.

## 10. Test WhatsApp and Threads placements while they are new
- WhatsApp Status ads launched in June 2025; hundreds of millions of people see them every day.
- They target by country, language, and the channels people follow — never by personal chats.
- Threads ads went global in Q2 2026. Check placement costs weekly and keep the ones with the cheapest sales.

## 11. Give each ad set ~50 conversions a week so Meta can learn
- Meta's learning phase needs about 50 optimization events within 7 days to stabilize delivery.
- Merge small ad sets into fewer, bigger ones so each one reaches that number faster.
- If you can't get 50 purchases, optimize one step earlier, like add to cart or a qualified lead.

## 12. Budget for higher prices every quarter; refresh creatives before fatigue
- In Q3 2026 price per ad rose 14% while ad impressions grew only 10%.
- Price per ad has gone up every quarter since Q3 2025, so a tired ad costs more each month.
- Meta makes about $685M a day from ads, and every advertiser competes for the same slower-growing inventory.

## 13. Measure incremental sales before you scale
- Meta's incremental attribution counts only sales the ad caused: +24% incremental conversions in Q4 2025.
- Run a conversion lift test before you raise budgets on retargeting or brand campaigns.
- Judge campaigns on new customers and blended revenue; treat in-platform ROAS as a rough guide. Retargeting takes credit for sales that would happen anyway.

## 14. Try Meta's AI recommendations — check each one before applying
- Advertisers who adopted the AI assistant's suggestions saw almost 5% more conversions at the same cost per result.
- The same advertisers also spent 9% more — check whether a suggestion simply raises your budget.
- Apply one recommendation at a time so you can see what actually moved results.

## 15. Plan for the audiences Meta tracks poorly
- About 65% of iPhone users decline tracking, so customer lists and server events matter most for them.
- EU users on "less personalized ads" are targeted mostly by current session, age, gender, and location.
- Teens under 18 can be targeted only by age and location, so the creative must do all the work.
- In the EU and UK, plan to win with creative more than with targeting.

## 16. What people ask Meta AI now shapes which ads they see
- Since December 16, 2025 Meta uses people's text and voice chats with Meta AI to personalize ads.
- Someone who asks Meta AI about running shoes can now be shown running shoe ads.
- This applies outside the EU, UK, and South Korea; chats on sensitive topics are excluded.

## 17. Leave winning ad sets alone
- Large budget jumps, new targeting, or swapped creatives send an ad set back into learning.
- Scale winners by raising budgets in small steps or by duplicating them into a new ad set.
- Add new concepts as new ads and leave the proven ones running untouched.

## 18. Explain to clients why ads feel like Meta is listening
- Meta has denied using the microphone for ads since 2016, and phones show a dot whenever the mic is on.
- Cox Media Group sold "Active Listening" ads in 2024; in 2026 the FTC found it never got any voice data.
- In 2025 the Facebook and Instagram Android apps linked incognito browsing to accounts through the Meta Pixel until Meta stopped it on June 3.
- The real sources are pixel and server data, Meta AI chats, and what people watch — put effort there.

## 19. Use regulation to predict where targeting gets weaker next
- A €390M fine in 2023 forced Meta to ask EU users for permission to personalize ads.
- The EU fined Meta €200M under the DMA in April 2025, and users can pay €5.99 a month to see no ads at all.
- About 20 US states now have privacy laws, so first-party data you collect yourself keeps getting more valuable.

## 20. Give Meta your best customers as a starting point
- Upload your customer list as a suggestion inside Advantage+ audience so Meta starts from real buyers.
- Lists of your highest-value customers teach Meta more than lists of every email you have.
- Refresh the list every month, because Meta's models learn from recent behavior.

## 21. Copy what already works — read competitors in the Meta Ad Library
- An ad that has run for 30 days or more is almost always a winner, because brands switch off losers fast.
- The creative with the most versions live at once is usually the one making them money.
- Search by the brand's domain and open its advertiser page — keyword search counts can be 10 to 20 times too high.

## Weekly Meta Ads checklist
- Check that purchases and qualified leads arrive through the Conversions API with email and phone attached.
- Launch 2 to 3 new concepts that differ in angle, format, and person on camera.
- Turn off ads flagged as fatigued or "Creative limited" and move budget to the newest winners.
- Compare cost per sale by placement, including Reels, WhatsApp Status, and Threads.
- Run a lift test before you raise budgets on retargeting.

## Honest limits for this user
- The paid tactics (Advantage+, CAPI, budgets, 50 conversions/week) need ad spend. With $0 budget, apply the free half first: one-buyer-per-creative, say-what-it-is in the first seconds, vertical Reels as default, 5–10 distinct concepts, and Threads/WhatsApp Status as free organic placements.
- Never present Meta Ads as free money. It is a paid amplifier: it multiplies a proven creative and a working offer, it does not fix a product nobody wants.
