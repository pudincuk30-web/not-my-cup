import csv

row_list = []
with open("../questions.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row_list.append([row["question"], row["wt"], row["gt"], row["yt"], row["ot"], row["bt"]])
print(row_list)
for read in row_list:
    for row in read:
        for ele in row:
            ele.strip()
print(row_list)

with open("../new_questions.csv") as file:
    reader = csv.DictWriter(file, fieldnames=["question", "wt", "gt", "yt", "ot", "bt"])
    for row in row_list:
        reader.writerow({"question" : row[0], "wt" : row[1], "gt" : row[2], "yt" : row[3], "ot" : row[4], "bt" : row[5]})
        