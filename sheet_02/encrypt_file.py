import sys

arguments = sys.argv

if(len(arguments) != 4):
    print("Usage: encrypt_file.py <input filename> <output filename> <keyphrase>")
    sys.exit(1)

original = sys.argv[1]
copy = sys.argv[2]
keyphrase = bytearray(sys.argv[3].encode("utf8"))

try:
    f = open(original, "rb")
    c = open(copy, "wb")
except:
    print("Error: Could not open file")
    sys.exit(1)

original_bytes= f.read()

result = bytearray(len(original_bytes))

for i in range(len(original_bytes)):
    result[i] = original_bytes[i] ^ keyphrase[i%len(keyphrase)]

c.write(result)
        