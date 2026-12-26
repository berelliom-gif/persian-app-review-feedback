# Labeling Guideline

Goal: decide the **type of feedback** in a user review of a mobile app. Every review gets exactly one of 5 labels.

## General rules
- Label from the **review text only**. Do not let the star rating, app or date influence you.
- Never leave a review unlabeled. If unsure, apply the boundary rules below.
- If a review contains several topics, label its **main** topic (the most emphasized or the first one).

## Classes

| Class | Definition | Example (Persian, with translation) |
|---|---|---|
| `bug` | Concrete malfunction: errors, crashes, hangs, failure to download or open, slowness, messages not sent or delivered, payment or wallet errors (without an explicit mention of an update). | پیام‌ها دیر ارسال می‌شن و گاهی اصلاً نمی‌رسن. ("Messages are sent late and sometimes never arrive.") |
| `update_issue` | A complaint **explicitly** attributed to an update or new version: broke after the update, a feature was removed, forced update, or a general objection to updates. | بعد از آپدیت جدید پیام‌ها دیر ارسال می‌شن. ("After the new update messages are sent late.") |
| `monetization` | Expensive prices or fares, fees, commissions, subscriptions, discount codes, intrusive ads. | |
| `praise` | Thanks or satisfaction, without a specific problem. | |
| `other` | Neutral or irrelevant text, questions, feature requests without a complaint, complaints about customer support or the chatbot, complaints about a service outside the app (driver or courier behavior). | |

## Boundary rules
1. If a review has several topics, label the main one.
2. An explicit mention of an update or new version means `update_issue`, even if the problem is a bug. Phrases such as "it became slow" or "it got broken" **without** mentioning an update mean `bug`.
3. Praise together with a concrete problem: label the problem, not `praise`. Praise together with a minor request: `praise`.
4. A concrete malfunction ("it does not download anything") is `bug`. A complaint about support or the chatbot is `other`.
5. A payment or wallet error is `bug`. An expensive fare or fee is `monetization`.
6. Commission and income complaints of drivers are `monetization`. Driver behavior (e.g. refusing a trip) is `other`.
7. Intrusive ads are always `monetization`, even if the review also mentions a cluttered look.
8. A feature request without a complaint is `other`.
9. Reviews mainly about the look, layout or ease of use do not belong to any of the 5 classes (see "Labeling process", step 6). If such a review also contains a concrete problem of another class, label that problem.
10. If unsure, choose according to these rules and move on.

## Versions
- [guideline v1](guidelines/guideline_v1.md): used for the 200 shared reviews.
- [guideline v2](guidelines/guideline_v2.md): after discussing the disagreements; 6 classes including `ui_ux`.
- This document: the final 5-class scheme (v2 without `ui_ux`).

## Labeling process
1. An early draft of the guideline had a class `feature_request`. Before labeling started, a look at the reviews showed that complaints about updates were much more frequent than feature requests, so it was replaced by `update_issue`. The result is guideline v1 (6 classes).
2. Two annotators independently labeled 200 shared reviews with v1 (Cohen's kappa = 0.82).
3. The 29 disagreements were discussed and the guideline was revised to v2 (more precise definitions and 9 boundary rules).
4. The remaining reviews were split into two halves of 808 and labeled by one annotator each under v2.
5. Later, the under-represented classes were supplemented with 208 manually found Cafe Bazaar reviews (`source` = `extra_manual`), labeled under v2.
6. Finally, `ui_ux` was removed from the dataset: it was the rarest class (147 reviews) and limited the size of the balanced dataset. All reviews labeled `ui_ux` were removed, which leaves the 5 classes above.
