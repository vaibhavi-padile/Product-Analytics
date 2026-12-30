-- Ordered user funnel: view_item > add_to_cart > begin_checkout > purchase
WITH e AS (
  SELECT user_pseudo_id u, event_name n, event_timestamp t
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
),
s1 AS (SELECT u, MIN(t) t FROM e WHERE n='view_item' GROUP BY u),
s2 AS (SELECT e.u, MIN(e.t) t FROM e JOIN s1 USING(u)
       WHERE e.n='add_to_cart' AND e.t>=s1.t GROUP BY e.u),
s3 AS (SELECT e.u, MIN(e.t) t FROM e JOIN s2 USING(u)
       WHERE e.n='begin_checkout' AND e.t>=s2.t GROUP BY e.u),
s4 AS (SELECT e.u, MIN(e.t) t FROM e JOIN s3 USING(u)
       WHERE e.n='purchase' AND e.t>=s3.t GROUP BY e.u),
f AS (
  SELECT 1 step, 'view_item' name, COUNT(*) users FROM s1 UNION ALL
  SELECT 2, 'add_to_cart', COUNT(*) FROM s2 UNION ALL
  SELECT 3, 'begin_checkout', COUNT(*) FROM s3 UNION ALL
  SELECT 4, 'purchase', COUNT(*) FROM s4
)
SELECT *,
  ROUND(100*users/LAG(users) OVER (ORDER BY step),1) pct_of_previous,
  ROUND(100*users/FIRST_VALUE(users) OVER (ORDER BY step),1) pct_of_first
FROM f ORDER BY step;
