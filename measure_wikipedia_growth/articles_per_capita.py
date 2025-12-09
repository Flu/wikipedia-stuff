import csv

def load_data(filename):
    data = []
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                language = row['Language']
                speakers = int(row['Speakers'])
                articles = int(row['Articles'])
                if speakers > 0:
                    ratio = articles / speakers
                    data.append((language, speakers, articles, ratio))
            except ValueError:
                continue
    return data

def main():
    filename = 'wikipedia_and_speakers.csv'
    data = load_data(filename)
    data.sort(key=lambda x: x[3], reverse=True)
    print(f"{'Language':<10} {'Speakers':>12} {'Articles':>10} {'Articles/Speaker':>18}")
    print("-" * 55)
    for lang, spk, art, ratio in data:
        print(f"{lang:<10} {spk:>12,} {art:>10,} {ratio:>18.6f}")

if __name__ == "__main__":
    main()
