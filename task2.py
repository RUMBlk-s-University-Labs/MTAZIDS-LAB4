# Люди, народжені у XIX столітті
from etl import F, read_data, write_data

result = (read_data("name.basics")
          .where(F.col("birthYear").between(1801, 1900))
          .select("primaryName", "birthYear"))

result.show(10, truncate=False)
write_data(result, "task2_born_19th_century")
