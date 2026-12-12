WITH annual AS (
  SELECT year, arrivals_m, nights_m,
         nights_m / arrivals_m AS stay_days,
         LAG(nights_m) OVER (ORDER BY year) AS prior_nights_m
  FROM tourism
)
SELECT year, arrivals_m, nights_m, stay_days,
       100.0 * (nights_m / prior_nights_m - 1) AS growth_pct,
       100.0 * nights_m / (SELECT nights_m FROM annual WHERE year = 2019) AS index_2019
FROM annual ORDER BY year;
