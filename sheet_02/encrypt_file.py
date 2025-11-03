import sys

arguments = sys.argv
original = sys.argv[1]
copy = sys.argv[2]
keyphrase = bytearray(sys.argv[3].encode("utf8"))

f = open(original, "rb")
c = open(copy, "wb")

original_bytes= f.read()

result = bytearray(len(original_bytes))

for i in range(len(original_bytes)):
    result[i] = original_bytes[i] ^ keyphrase[i%len(keyphrase)]

c.write(result)
        