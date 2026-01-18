import sys

if len(sys.argv) == 2:
    num = int(sys.argv[1])
else:
    num = 3

cube = num ** 3
print("Number:", num)
print("Cube:", cube)
