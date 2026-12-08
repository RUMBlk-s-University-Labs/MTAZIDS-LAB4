"""Спільна частина ETL-конвеєра: сесія Spark, схеми IMDb, читання та запис."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.environ.setdefault("SPARK_CONF_DIR", str(ROOT / "conf"))
os.environ.setdefault("SPARK_LOCAL_IP", "127.0.0.1")

import pyspark.sql.functions as F
import pyspark.sql.types as T
from pyspark.sql import SparkSession

DATA_DIR = ROOT / "imdb-data"
RESULTS_DIR = ROOT / "imdb-results"

spark = (SparkSession.builder
         .master("local[*]")
         .appName("imdb-etl")
         .config("spark.driver.memory", "4g")
         .config("spark.sql.shuffle.partitions", "64")
         .config("spark.ui.showConsoleProgress", "false")
         .config("spark.local.dir", str(ROOT / "spark-tmp"))
         .getOrCreate())
spark.sparkContext.setLogLevel("ERROR")


def schema(**columns):
    types = {"s": T.StringType(), "i": T.IntegerType(), "f": T.DoubleType()}
    return T.StructType([T.StructField(name, types[kind], True) for name, kind in columns.items()])


SCHEMAS = {
    "name.basics": schema(nconst="s", primaryName="s", birthYear="i", deathYear="i",
                          primaryProfession="s", knownForTitles="s"),
    "title.akas": schema(titleId="s", ordering="i", title="s", region="s", language="s",
                         types="s", attributes="s", isOriginalTitle="i"),
    "title.basics": schema(tconst="s", titleType="s", primaryTitle="s", originalTitle="s", isAdult="i",
                           startYear="i", endYear="i", runtimeMinutes="i", genres="s"),
    "title.crew": schema(tconst="s", directors="s", writers="s"),
    "title.episode": schema(tconst="s", parentTconst="s", seasonNumber="i", episodeNumber="i"),
    "title.principals": schema(tconst="s", ordering="i", nconst="s", category="s", job="s", characters="s"),
    "title.ratings": schema(tconst="s", averageRating="f", numVotes="i"),
}


def read_data(name):
    """Extract: TSV без лапок-обмежувачів, пропуски позначені як \\N."""
    return spark.read.csv(str(DATA_DIR / f"{name}.tsv.gz"), schema=SCHEMAS[name],
                          header=True, sep="\t", quote="", nullValue="\\N")


def original_titles():
    return (read_data("title.akas")
            .where(F.col("isOriginalTitle") == 1)
            .select(F.col("titleId").alias("tconst"), "title"))


def write_data(df, task_name):
    """Load: результат у стиснені TSV-файли; повертає записане для перевірки."""
    path = str(RESULTS_DIR / task_name)
    df.write.csv(path, header=True, sep="\t", mode="overwrite", compression="gzip")
    saved = spark.read.csv(path, header=True, sep="\t")
    print(f"Записано рядків: {saved.count()} -> imdb-results/{task_name}")
