# Labeling Guideline v2

Written after the 29 disagreements on the shared sample were discussed. Used for the remaining reviews (two halves of 808) and for the manually added reviews. The final dataset uses a 5-class version of this guideline, see [GUIDELINE.md](../GUIDELINE.md).

Goal: decide the **type of feedback** in a user review of a mobile app. Every review gets exactly one label.

## General rules
- Label from the **review text only**. Do not let the star rating, app or date influence you.
- Never leave a review unlabeled. If unsure, apply the boundary rules below.
- If a review contains several topics, label its **main** topic (the most emphasized or the first one).

## Classes (6)

| Class | Definition | Example (Persian, with translation) |
|---|---|---|
| `bug` | Concrete malfunction: errors, crashes, hangs, failure to download or open, slowness, messages not sent or delivered, payment or wallet errors (without an explicit mention of an update). | پیام‌ها دیر ارسال می‌شن و گاهی اصلاً نمی‌رسن. ("Messages are sent late and sometimes never arrive.") |
| `update_issue` | A complaint **explicitly** attributed to an update or new version: broke after the update, a feature was removed, forced update, or a general objection to updates. | بعد از آپدیت جدید پیام‌ها دیر ارسال می‌شن. ("After the new update messages are sent late.") |
| `ui_ux` | Look, layout or ease of use (without an explicit mention of an update). | |
| `monetization` | Expensive prices or fares, fees, commissions, subscriptions, discount codes, intrusive ads. | |
| `praise` | Thanks or satisfaction, without a specific problem. | |
| `other` | Neutral or irrelevant text, questions, feature requests without a complaint, complaints about customer support or the chatbot, complaints about a service outside the app (driver or courier behavior). | |

## Boundary rules
1. If a review has several topics, label the main one.
2. An explicit mention of an update or new version means `update_issue`, even if the problem is a bug or a UI issue. Phrases such as "it became slow" or "it got broken" **without** mentioning an update mean `bug`.
3. Praise together with a concrete problem: label the problem, not `praise`. Praise together with a minor request: `praise`.
4. A concrete malfunction ("it does not download anything") is `bug`. A complaint about support or the chatbot is `other`.
5. A payment or wallet error is `bug`. An expensive fare or fee is `monetization`.
6. Commission and income complaints of drivers are `monetization`. Driver behavior (e.g. refusing a trip) is `other`.
7. Intrusive ads are always `monetization`, even if the review also mentions a cluttered look.
8. A feature request without a complaint is `other`.
9. If unsure, choose according to these rules and move on.

## What changed from v1
Definitions of `bug` (payment and wallet errors, failure to download), `monetization` (commissions) and `other` (support, chatbot, driver behavior) were made more precise, and rules 3 to 7 were added or extended.
