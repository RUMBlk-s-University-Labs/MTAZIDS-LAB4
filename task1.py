# Назви, доступні в Україні (region = UA)
from etl import F, read_data, write_data

result = (read_data("title.akas")
          .where(F.col("region") == "UA")
          .select(F.col("titleId"), F.col("title").alias("title_in_Ukraine")))

result.show(10, truncate=False)
write_data(result, "task1_ua_titles")
