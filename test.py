# file: script.py
import sys

filename = sys.argv[0]  # first argument after script name
with open(filename, "r") as file:
    print(file.read())
