# Візуалізація результатів ETL (читає TSV з imdb-results/)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHARTS = ROOT / "charts"
CHARTS.mkdir(exist_ok=True)


def load(task):
    parts = sorted((ROOT / "imdb-results" / task).glob("part-*.csv.gz"))
    return pd.concat([pd.read_csv(p, sep="\t", quoting=3) for p in parts], ignore_index=True)


def save(name):
    plt.tight_layout()
    plt.savefig(CHARTS / f"{name}.png", dpi=150)
    plt.close()
    print("charts/" + name + ".png")


born = load("task2_born_19th_century")
born["birthYear"].plot.hist(bins=range(1800, 1901, 10), figsize=(8, 4), edgecolor="white")
plt.title("Люди, народжені у XIX столітті")
plt.xlabel("Рік народження")
plt.ylabel("Кількість людей")
save("born")

long_movies = load("task3_long_movies")
long_movies["runtimeMinutes"].clip(upper=300).plot.hist(bins=36, figsize=(8, 4), edgecolor="white")
plt.title("Тривалість фільмів понад 2 години")
plt.xlabel("Хвилини (300 – 300 і більше)")
plt.ylabel("Кількість фільмів")
save("long_movies")

adult = load("task5_adult_by_region").head(20)
adult.plot.bar(x="region", y="adult_titles", figsize=(8, 4), legend=False)
plt.title("«Дорослі» твори за регіонами (топ-20)")
plt.xlabel("Регіон")
plt.ylabel("Кількість назв")
save("adult")

series = load("task6_top_series_by_episodes").head(15).iloc[::-1]
series.plot.barh(x="title", y="episodes", figsize=(8, 5), legend=False)
plt.title("Серіали з найбільшою кількістю епізодів (топ-15)")
plt.xlabel("Кількість епізодів")
plt.ylabel("")
save("series")

decades = load("task7_top10_by_decade")
leaders = decades[decades["rank"] == 1].sort_values("decade").tail(12)
labels = leaders["decade"].astype(str) + ": " + leaders["primaryTitle"].str.slice(0, 45)
plt.figure(figsize=(8, 5))
plt.barh(labels, leaders["numVotes"])
plt.title("Найпопулярніший твір кожного десятиліття")
plt.xlabel("Кількість голосів")
save("decades")

genres = load("task8_top10_by_genre")
top = genres[genres["rank"] == 1].sort_values("numVotes")
labels = top["genre"] + ": " + top["primaryTitle"].str.slice(0, 45)
plt.figure(figsize=(8, 8))
plt.barh(labels, top["numVotes"])
plt.title("Найпопулярніший твір кожного жанру")
plt.xlabel("Кількість голосів")
save("genres")
