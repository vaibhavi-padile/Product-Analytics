# Product Analytics: Funnel, Retention and A/B Test

![Dashboard](images/dashboard.png)

## Findings
**Funnel (GA4 e-commerce sample, Nov 2020 - Jan 2021, users in step order)**

| Step | Users | % of previous |
|---|---|---|
| View item | 61,252 | - |
| Add to cart | 12,538 | 20.5 |
| Begin checkout | 5,034 | 40.1 |
| Purchase | 2,856 | 56.7 |

The largest drop is between viewing a product and adding it to the cart, so product pages are the first thing to test.

**Retention (255,189 new users)**
- Week 1: 3.8%, week 2: 1.6%, week 4: 0.9% (weighted by cohort size).
- Cohorts from 13-27 December had lower week-1 retention (2.4-2.8%) than November cohorts (about 4-5%). Holiday shopping is a possible reason, not a proven one.

**A/B test (Cookie Cats, a separate mobile game dataset)**

| Retention | Gate 30 | Gate 40 | p |
|---|---|---|---|
| Day 1 | 44.82% | 44.23% | 0.074 |
| Day 7 | 19.02% | 18.20% | 0.0016 |

Recommendation: keep the gate at level 30.

## Caveats
- 4,419 users purchased, but only 2,856 appear in the ordered funnel. Do not read 4.7% as the site conversion rate.
- The GA4 data is an obfuscated sample covering three months.
- A/B group sizes (44,700 vs 45,489) differ from a 50/50 split (p = 0.0086). Assignment should be checked.

## Structure and how to run
- `sql/`: BigQuery queries
- `data/`: query results
- `python/dashboard.py`: run `python python/dashboard.py` to rebuild the chart
- `python/ab_test.py`: get `cookie_cats.txt` (search "Cookie Cats A/B testing" on Kaggle), then `python python/ab_test.py cookie_cats.txt`
- Requires: pandas, scipy, matplotlib
