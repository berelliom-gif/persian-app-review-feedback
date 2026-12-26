
# persian-app-review-feedback
Persian app-review dataset: 1,877 Cafe Bazaar reviews labeled by feedback type (5 classes).
LICENSE

This repository combines material with different rights holders, so it has
three parts.

1. Annotations, guidelines and documentation
   (the "label" column, annotation/, GUIDELINE.md, guidelines/, README.md)

   Copyright (c) 2026 [Team members' names]

   Licensed under the Creative Commons Attribution-NonCommercial 4.0
   International license (CC BY-NC 4.0).
   Legal code: https://creativecommons.org/licenses/by-nc/4.0/legalcode

2. Code (scripts/)

   MIT License

   Copyright (c) 2026 [Team members' names]

   Permission is hereby granted, free of charge, to any person obtaining a copy
   of this software and associated documentation files (the "Software"), to deal
   in the Software without restriction, including without limitation the rights
   to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
   copies of the Software, and to permit persons to whom the Software is
   furnished to do so, subject to the following conditions:

   The above copyright notice and this permission notice shall be included in
   all copies or substantial portions of the Software.

   THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
   IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
   FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
   AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
   LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
   OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
   SOFTWARE.

3. Review texts (the "comment" column)

   The review texts were written by users of Cafe Bazaar. They remain the
   property of their authors and are subject to Cafe Bazaar's terms. They are
   included only for educational and research purposes, and this repository
   grants no license to them. Do not use them commercially. Usernames were not
   collected. If you are the author of a review and want it removed, contact
   [contact e-mail].

# Persian App Review Feedback Dataset

1877 Persian user reviews of four Iranian apps (Eitaa, Tapsi, Snapp, Divar), taken from Cafe Bazaar and manually labeled by **feedback type** (not sentiment) into 5 classes: `bug`, `update_issue`, `monetization`, `praise`, `other`. The repository contains the full labeled data (natural class distribution, plus manually added reviews for under-represented classes) and a **class-balanced version** (1495 reviews, 299 per class). No train/validation/test split is provided; create splits before fine-tuning.

## Overview
- **Task:** single-label text classification. Input: one review. Output: one of 5 feedback types.
- **Language:** Persian (Farsi).
- **Intended use:** training and evaluating text classifiers, including parameter-efficient fine-tuning (PEFT) of language models.

## Data collection
The dataset has two parts, recorded in the `source` column.

**1. Core collection (1725 reviews; `source` = `shared`, `own_1`, `own_2`)**
- **Source:** Cafe Bazaar reviews of four popular Iranian apps: Eitaa (messenger), Tapsi and Snapp (ride hailing), Divar (classifieds).
- **Method:** a JavaScript snippet run in the browser, using the same JSON requests the website sends to load reviews (10 reviews per request, 1-2 seconds between requests).
- **Cleaning:** Persian text only, at least 3 words, duplicates removed (1,819 reviews collected, 3 duplicate texts removed). Reviews of the removed class `ui_ux` were dropped afterwards (see below).
- **Period:** about one year (approx. December 2025 - December 2026). The `date` column uses the Solar Hijri calendar.

**2. Manually added reviews (152 reviews; `source` = `extra_manual`)**
- Added later to enlarge the under-represented classes.
- The reviews were found **manually** on Cafe Bazaar (targeted search, not random sampling) and labeled manually under the guideline. Reviews already in the core part, duplicates, non-Persian and very short reviews were removed (283 submitted, 208 kept), and reviews of the removed class `ui_ux` were dropped afterwards.
- Their `id` (`x_0001`, ...) is not a Cafe Bazaar id and their `date` is empty. They are not part of the agreement sample below.

Usernames were **not** stored. Star ratings of the full dataset: 1-star: 907, 2-star: 231, 3-star: 205, 4-star: 119, 5-star: 415.

| App | Package | Full | Balanced |
|---|---|---|---|
| Eitaa | `ir.eitaa.messenger` | 667 | 563 |
| Tapsi | `taxi.tap30.passenger` | 520 | 393 |
| Snapp | `cab.snapp.passenger` | 459 | 364 |
| Divar | `ir.divar` | 231 | 175 |

## Classes and distribution
Definitions and boundary rules are in [GUIDELINE.md](GUIDELINE.md).

| Class | Full dataset | Share | of which `extra_manual` | Balanced dataset |
|---|---|---|---|---|
| `bug` | 353 | 18.8% | 0 | 299 |
| `update_issue` | 345 | 18.4% | 45 | 299 |
| `monetization` | 356 | 19.0% | 18 | 299 |
| `praise` | 299 | 15.9% | 89 | 299 |
| `other` | 524 | 27.9% | 0 | 299 |
| **Total** | **1877** | | **152** | **1495** |

### Removed class: `ui_ux`
Labeling started with 6 classes; the sixth, `ui_ux` (look, layout, ease of use), was removed from the final dataset together with its 147 reviews. It was the rarest class (147 of 2,024 reviews, 7.3%) and limited the balanced dataset to 882 reviews. Without it, the balanced dataset has 1495 reviews. As a consequence, reviews mainly about look and layout are not represented, and some remaining reviews may still mention them.

## Annotation and quality metrics
- **Manual labeling** by two annotators following a written guideline. In the core collection, annotators saw only the review text; star rating, app and date were hidden.
- **Shared sample:** 200 reviews, stratified by star rating (50 / 35 / 35 / 30 / 50 reviews for 1 to 5 stars), were labeled independently by both annotators with the original 6-class scheme.
- **Inter-annotator agreement:** Cohen's kappa = **0.82**, observed agreement = **85.5%** (171 of 200), measured with the 6 classes. On the 190 reviews that neither annotator labeled `ui_ux`, the 5-class kappa is **0.83** (agreement 86.8%). Both annotators' labels and the final label are in `annotation/shared_200.csv`; the column `in_final_dataset` is false for the 9 shared reviews whose final label was `ui_ux`.
- **Adjudication:** the 29 disagreements were resolved by discussion and the guideline was revised (v1 to v2). The final label of the shared reviews is the post-discussion label.
- **Remaining core reviews:** the other 1,616 reviews were split into two random halves of 808 (stratified by app and star level); each annotator labeled one half under guideline v2.
- **Label review:** 72 manually added reviews turned out to be already in the core collection. The new label equalled the original label in 78% of these cases (56 of 72). The 16 disagreements were reviewed by the team and the dataset labels were corrected (12 changed, 4 kept).

## Balancing
`dataset_balanced.csv` is built by **random undersampling** to the size of the smallest class (`praise`, 299 reviews): 299 random reviews per class, seed 42 (`scripts/make_balanced.py`). It contains **no duplicated reviews**, so it can be split into train/validation/test safely. Oversampling by repetition was deliberately avoided, because repeated reviews would leak across splits. The cost is that 382 labeled reviews (20.4%) are left out of the balanced file; they remain in `dataset_full.csv`.

## Files
| File | Content |
|---|---|
| `data/dataset_balanced.csv`, `.json` | Balanced dataset, 1495 reviews (299 per class) |
| `data/dataset_full.csv`, `.json` | All 1877 labeled reviews, natural distribution plus manual additions |
| `annotation/shared_200.csv` | Independent labels of both annotators and final label for the 200 shared reviews |
| `scripts/make_balanced.py` | Reproduces the balanced files from the full file |
| `GUIDELINE.md` | Final labeling guideline (5 classes) and labeling process |
| `guidelines/guideline_v1.md`, `guideline_v2.md` | Earlier versions of the guideline (v1: used for the 200 shared reviews; v2: after discussing the disagreements) |
| `LICENSE` | Licenses of the annotations, the code and the review texts |

Columns of the data files (the JSON files hold a list of objects with the same fields; empty dates are `null`): `id`, `app` (package name), `rate` (1-5 stars), `date` (Solar Hijri; empty for `extra_manual`), `comment` (review text), `label`, `source` (`shared`, `own_1`, `own_2`, `extra_manual`).

## Limitations
- Only four apps from one store. About half of the core reviews are 1-star.
- The `extra_manual` reviews were selected by targeted search, so they do not follow the natural distribution of reviews and may be easier or more typical for their class. Consider keeping them out of validation and test data.
- App and class are correlated: Eitaa has no `monetization` reviews and accounts for most `update_issue` and `praise` extras.
- The annotators' own halves have significantly different label distributions (chi-square test, p < 0.001) although the halves are matched by app and rating, so the kappa measured on the shared sample may be optimistic for the whole dataset.
- The label review above found disagreements mostly around `ui_ux` versus `bug` and `other`. Similar label noise may remain in reviews that were not re-checked.
- There is no class for UI/UX feedback (see above).
- The kappa sample is stratified by rating and is not representative of the full data.
- The website probably returns reviews ordered by likes, which may favor popular and longer reviews.

## Ethics and license
- **Annotations, guidelines and documentation:** CC BY-NC 4.0. **Code:** MIT. See `LICENSE`.
- **Review texts** belong to their authors (Cafe Bazaar users). They are included only for **educational and research purposes**; no license to them is granted and commercial use is not permitted.
- Usernames were not collected. On request of an author, a review will be removed.

## Authors
[Team members' names], course [course name]
