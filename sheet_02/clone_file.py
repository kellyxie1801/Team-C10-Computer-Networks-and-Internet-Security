import sys

arguments = sys.argv
original = sys.argv[1]
copy = sys.argv[2]

f = open(original, "rb")
c = open(copy, "wb")

for line in f:
    c.write(line)