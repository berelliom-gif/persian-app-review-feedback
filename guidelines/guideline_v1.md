# Labeling Guideline v1

Used by both annotators for the 200 shared reviews (kappa sample). Superseded by [v2](guideline_v2.md).

Goal: decide the **type of feedback** in a user review of a mobile app. Every review gets exactly one label.

## General rules
- Label from the **review text only**. Do not let the star rating, app or date influence you.
- Never leave a review unlabeled.

## Classes (6)

| Class | Definition |
|---|---|
| `bug` | Errors, crashes, hangs, a part of the app not working, slowness, messages not sent or delivered (without an explicit mention of an update). |
| `update_issue` | A complaint **explicitly** attributed to an update or new version: broke after the update, a feature was removed, forced update, or a general objection to updates. |
| `ui_ux` | Look, layout or ease of use (without an explicit mention of an update). |
| `monetization` | Expensive prices or fares, fees, subscriptions, discount codes, intrusive ads. |
| `praise` | Thanks or satisfaction, without a problem. |
| `other` | Neutral or irrelevant text, questions, feature requests without a complaint, or complaints about a service outside the app (driver, courier, support). |

## Boundary rules
1. If a review has several topics, label the main one (the most emphasized or the first one).
2. An explicit mention of an update or new version means `update_issue`, even if the problem is a bug or a UI issue.
3. A payment error caused by the app is `bug`. An expensive fare or fee is `monetization`.
4. Praise together with a minor request is `praise`. A feature request without a complaint is `other`.
5. If unsure, choose according to these rules and move on.

## Example
- "After the new update messages are sent late and sometimes never arrive." (بعد از آپدیت جدید پیام‌ها دیر ارسال می‌شن و گاهی اصلاً نمی‌رسن.) -> `update_issue`
