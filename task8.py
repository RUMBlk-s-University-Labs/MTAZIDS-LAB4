# 10 найпопулярніших творів кожного жанру (за кількістю голосів)
from pyspark.sql import Window

from etl import F, read_data, write_data

titles = (read_data("title.basics")
          .where((F.col("isAdult") == 0) & F.col("genres").isNotNull() & (F.col("titleType") != "tvEpisode"))
          .withColumn("genre", F.explode(F.split("genres", ","))))

window = Window.partitionBy("genre").orderBy(F.desc("numVotes"), F.desc("averageRating"), "tconst")

result = (titles.join(read_data("title.ratings"), "tconst")
          .withColumn("rank", F.row_number().over(window))
          .where(F.col("rank") <= 10)
          .select("genre", "rank", "primaryTitle", "numVotes", "averageRating")
          .orderBy("genre", "rank"))

result.show(20, truncate=40)
write_data(result, "task8_top10_by_genre")
