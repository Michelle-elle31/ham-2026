import serial

PORT = "/dev/cu.usbmodem1441201"

query = bytes([
    0xFE, 0xFE,
    0xA4,
    0xE0,
    0x03,
    0xFD
])

ser = serial.Serial(
    PORT,
    19200,
    timeout=1
)

ser.write(query)

data = ser.read(100)

print("RAW:", data.hex())

ser.close()
