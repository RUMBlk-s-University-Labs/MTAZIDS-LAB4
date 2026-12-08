# Перевірка середовища: тестовий DataFrame, схема та план виконання
from etl import F, schema, spark

test = spark.createDataFrame([("Tonya", 18), ("Nina", 44), ("Oleh", 31)], schema(name="s", age="i"))

test.show()
test.printSchema()
test.where(F.col("age") > 20).explain()
