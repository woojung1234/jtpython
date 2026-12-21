import csv
from collections import defaultdict
cnt = 0
with open("/Users/woojung/Workspace/uv-python-project/jumpto/readfile/subway.csv", encoding="cp949") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        cnt += 1
print(cnt)
