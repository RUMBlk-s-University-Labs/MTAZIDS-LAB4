# Кількість епізодів у серіалах, топ-50 (Spark SQL)
from etl import read_data, spark, write_data

read_data("title.episode").createOrReplaceTempView("episode")
read_data("title.akas").createOrReplaceTempView("akas")

result = spark.sql("""
    WITH counts AS (
        SELECT parentTconst, COUNT(*) AS episodes
        FROM episode
        GROUP BY parentTconst
    )
    SELECT a.title, c.episodes
    FROM counts AS c
    JOIN akas AS a ON a.titleId = c.parentTconst AND a.isOriginalTitle = 1
    ORDER BY c.episodes DESC, a.title
    LIMIT 50
""")

result.show(20, truncate=False)
write_data(result, "task6_top_series_by_episodes")
