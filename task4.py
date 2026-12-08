# Актори та акторки, назви творів і зіграні персонажі
from etl import F, original_titles, read_data, write_data

roles = (read_data("title.principals")
         .where(F.col("category").isin("actor", "actress") & F.col("characters").isNotNull())
         .select("tconst", "nconst", "characters"))
names = read_data("name.basics").select("nconst", "primaryName")

result = (roles.join(names, "nconst")
          .join(original_titles(), "tconst")
          .select("primaryName", "title", "characters"))

result.show(10, truncate=40)
write_data(result, "task4_actors_characters")
