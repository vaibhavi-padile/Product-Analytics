-- Weekly retention by first-visit cohort (weeks start Sunday)
WITH e AS (
  SELECT user_pseudo_id u, event_name n,
         DATE_TRUNC(PARSE_DATE('%Y%m%d', event_date), WEEK) wk
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
  WHERE _TABLE_SUFFIX <= '20210130'
),
c AS (SELECT u, MIN(wk) cohort FROM e WHERE n='first_visit' GROUP BY u)
SELECT cohort, DATE_DIFF(e.wk, cohort, WEEK) week_no,
       COUNT(DISTINCT e.u) users
FROM c JOIN e USING(u)
WHERE e.wk >= cohort
GROUP BY cohort, week_no
ORDER BY cohort, week_no;
