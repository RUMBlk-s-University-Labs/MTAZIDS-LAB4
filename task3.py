# Фільми, що тривають понад 2 години
from etl import F, original_titles, read_data, write_data

long_movies = (read_data("title.basics")
               .where((F.col("titleType") == "movie") & (F.col("runtimeMinutes") > 120))
               .select("tconst", "runtimeMinutes"))

result = (long_movies.join(original_titles(), "tconst")
          .select("title", "runtimeMinutes"))

result.show(10, truncate=False)
write_data(result, "task3_long_movies")
