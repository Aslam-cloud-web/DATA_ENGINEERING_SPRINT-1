import csv 

with open ("data/raw/practice/tiny.csv", newline="", encoding="utf-8") as f :
    reader = csv.reader(f)
    for row in reader :
        print(row)
