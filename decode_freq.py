freq_bytes = bytes.fromhex("0000043704")

freq = 0

for i, b in enumerate(freq_bytes):
    low = b & 0x0F
    high = (b >> 4) & 0x0F

    freq += low * (10 ** (i * 2))
    freq += high * (10 ** (i * 2 + 1))

print(freq)
print(freq / 1000000, "MHz")
