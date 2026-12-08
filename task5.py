# Кількість "дорослих" творів за регіонами, топ-100 (Spark SQL)
from etl import read_data, spark, write_data

read_data("title.basics").createOrReplaceTempView("basics")
read_data("title.akas").createOrReplaceTempView("akas")

result = spark.sql("""
    SELECT a.region, COUNT(DISTINCT b.tconst) AS adult_titles
    FROM basics AS b
    JOIN akas AS a ON a.titleId = b.tconst
    WHERE b.isAdult = 1 AND a.region IS NOT NULL
    GROUP BY a.region
    ORDER BY adult_titles DESC, a.region
    LIMIT 100
""")

result.show(20)
write_data(result, "task5_adult_by_region")
