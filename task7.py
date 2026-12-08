# 10 найпопулярніших творів кожного десятиліття (за кількістю голосів)
from pyspark.sql import Window

from etl import F, read_data, write_data

titles = (read_data("title.basics")
          .where((F.col("isAdult") == 0) & F.col("startYear").isNotNull() & (F.col("titleType") != "tvEpisode"))
          .withColumn("decade", (F.floor(F.col("startYear") / 10) * 10).cast("int")))

window = Window.partitionBy("decade").orderBy(F.desc("numVotes"), F.desc("averageRating"), "tconst")

result = (titles.join(read_data("title.ratings"), "tconst")
          .withColumn("rank", F.row_number().over(window))
          .where(F.col("rank") <= 10)
          .select("decade", "rank", "primaryTitle", "numVotes", "averageRating")
          .orderBy(F.desc("decade"), "rank"))

result.show(20, truncate=40)
write_data(result, "task7_top10_by_decade")
