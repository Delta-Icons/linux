#!/usr/bin/python3
import os
import csv


with open("web/ToAddBack.txt", 'r') as f:
    data = csv.reader(f)
    print("hi")
    for row in data:
        os.symlink(f"../../scalable/web/{row[1]}", f"web/{row[0]}")
        print(f"Created link for aliases/web/{row[0]}, at scalable/web/{row[1]}")
