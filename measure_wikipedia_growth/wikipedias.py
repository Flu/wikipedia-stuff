import matplotlib.pyplot as plt
from datetime import datetime
from dateutil import parser
import matplotlib.dates as mdates

def parse_date(date_str):
    try:
        return parser.parse(date_str, dayfirst=True)
    except Exception as e:
        print(f"Error parsing date '{date_str}': {e}")
        return None

def compute_growth_rate(dates, counts, steps=4):
    if len(dates) < 2:
        return 0
    dates = dates[-steps:]
    counts = counts[-steps:]
    deltas = []
    for i in range(1, len(dates)):
        delta_days = (dates[i] - dates[i-1]).days
        delta_articles = counts[i] - counts[i-1]
        if delta_days > 0:
            deltas.append(delta_articles / (delta_days / 30.44))  # Approximate month length
    return sum(deltas) / len(deltas) if deltas else 0

def plot_wikipedia_growth(wiki_data):
    plt.figure(figsize=(12, 6))
    for wiki_name, data_points in wiki_data.items():
        dates = []
        counts = []
        for date_str, count in data_points:
            date = parse_date(date_str)
            if date:
                dates.append(date)
                counts.append(count)
        if dates and counts:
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

# Historical article count milestones for various Wikipedias
wiki_data = {
    "Romanian Wikipedia": [
        ("October 2003", 250),
        ("7 April 2004", 5000),
        ("12 December 2004", 10000),
        ("5 January 2007", 50000),
        ("11 January 2008", 100000),
        ("21 May 2009", 125000),
        ("13 September 2010", 150000),
        ("5 August 2012", 200000),
        ("25 July 2014", 250000),
        ("13 April 2015", 300000),
        ("2 September 2015", 350000),
        ("14 August 2019", 400000),
        ("15 May 2024", 450000),
        ("27 October 2024", 500000),
        ("16 May 2025", 513136),
    ],
    "Ukrainian Wikipedia": [
        ("30 January 2004", 1),
        ("4 April 2004", 1000),
        ("18 June 2004", 5000),
        ("16 December 2004", 10000),
        ("1 October 2005", 20000),
        ("15 October 2006", 30000),
        ("12 November 2006", 40000),
        ("16 January 2007", 50000),
        ("17 May 2007", 60000),
        ("9 September 2007", 70000),
        ("13 December 2007", 80000),
        ("24 January 2008", 90000),
        ("28 March 2008", 100000),
        ("13 July 2008", 120000),
        ("30 May 2009", 150000),
        ("7 April 2010", 200000),
        ("20 December 2010", 250000),
        ("7 July 2011", 300000),
        ("28 December 2011", 350000),
        ("20 September 2012", 400000),
        ("12 May 2014", 500000),
        ("13 November 2015", 600000),
        ("4 June 2017", 700000),
        ("10 July 2018", 800000),
        ("19 April 2019", 900000),
        ("23 March 2020", 1000000),
        ("5 July 2021", 1100000),
        ("10 October 2022", 1200000),
        ("9 December 2023", 1300000),
        ("16 May 2025", 1377158),
    ],
    "Polish Wikipedia": [
        ("26 September 2001", 1),
        ("11 november 2001", 500),
        ("27 december 2001", 564),
        ("12 january 2002", 815),
        ("9 february 2002", 1083),
        ("1 may 2002", 2199),
        ("22 may 2003", 10000),
        ("31 december 2004", 50000),
        ("21 december 2005", 150000),
        ("14 may 2008", 500000),
        ("14 July 2008", 520000),
        ("30 april 2009", 600000),
        ("12 november 2009", 650000),
        ("12 may 2010", 700000),
        ("22 november 2010", 750000),
        ("10 may 2011", 800000),
        ("12 december 2011", 850000),
        ("4 june 2012", 900000),
        ("13 february 2013", 950000),
        ("24 september 2013", 1000000),
        ("16 march 2014", 1100000),
        ("14 december 2021", 1500000),
        ("27 january 2024", 1600000),
        ("3 march 2025", 1650000),
        ("15 May 2025", 1657450),
        ("16 May 2025", 1657577),
    ],
    "Bulgarian Wikipedia": [
        ("3 October 2004", 10000),
        ("26 December 2007", 50000),
        ("24 May 2010", 100000),
        ("17 July 2013", 150000),
        ("12 June 2015", 200000),
        ("15 June 2024", 299134),
    ],
}

plot_wikipedia_growth(wiki_data)
