import csv, json

data = json.load(open('catalogue.json', encoding='utf-8'))
cars = {r['t']: r for r in data['releases']}

with open('yeni-arabalar.csv', encoding='utf-8-sig', newline='') as f:
    for row in csv.DictReader(f):
        code = (row.get('kod') or '').strip().upper()
        name = (row.get('isim') or '').strip()
        if not code or not name:
            continue
        year = (row.get('yil') or '').strip()
        cars[code] = {'t': code, 'n': name, 's': (row.get('seri') or '').strip(),
                      'y': int(year) if year.isdigit() else 0,
                      'c': (row.get('numara') or '').strip()}

data['releases'] = list(cars.values())
json.dump(data, open('catalogue.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('Toplam:', len(cars))
