import matplotlib.pyplot as plt
from datetime import datetime
from dateutil import parser
import os
import csv

def parse_date(date_str):
    try:
        return parser.parse(date_str)
    except Exception as e:
        print(f"Error parsing date '{date_str}': {e}")
        return None

def compute_growth_rate(dates, counts, steps=12):
    if len(dates) < 2:
        return 0
    dates = dates[-steps:]
    counts = counts[-steps:]
    deltas = []
    for i in range(1, len(dates)):
        delta_days = (dates[i] - dates[i - 1]).days
        delta_articles = counts[i] - counts[i - 1]
        if delta_days > 0:
            deltas.append(delta_articles / (delta_days / 30.44))  # Avg month length
    return sum(deltas) / len(deltas) if deltas else 0

def read_csv_wiki_data(folder="."):
    csv_data = {}
    for filename in os.listdir(folder):
        if filename.endswith(".csv"):
            lang_code = filename.replace(".csv", "").upper()
            data = []
            with open(os.path.join(folder, filename), newline='', encoding="utf-8") as csvfile:
                reader = csv.reader(csvfile)
                for row in reader:
                    if len(row) >= 2:
                        date = parse_date(row[0])
                        try:
                            count = int(row[1])
                        except ValueError:
                            continue
                        if date:
                            data.append((date, count))
            if data:
                csv_data[f"{lang_code} Wikipedia"] = sorted(data, key=lambda x: x[0])
    return csv_data

def plot_wikipedia_growth(csv_folder="."):
    wiki_data = read_csv_wiki_data(csv_folder)

    plt.figure(figsize=(12, 6))

    for wiki_name, data_points in wiki_data.items():
        dates = [dp[0] for dp in data_points]
        counts = [dp[1] for dp in data_points]
        growth_rate = compute_growth_rate(dates, counts)
        label = f"{wiki_name} - {growth_rate:.0f} articles/month"
        plt.plot(dates, counts, marker='o', label=label)

    plt.xlabel("Date")
    plt.ylabel("Number of Articles")
    plt.title("Wikipedia Article Count Over Time")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

plot_wikipedia_growth(csv_folder=".")
