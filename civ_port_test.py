import serial

ports = [
    "/dev/cu.usbmodem1441201",
    "/dev/cu.usbmodem1441203"
]

for port in ports:
    try:
        ser = serial.Serial(port, 115200, timeout=1)

        print("OPEN:", port)

        data = ser.read(100)

        print("DATA:", data)

        ser.close()

    except Exception as e:
        print("ERROR:", port, e)
