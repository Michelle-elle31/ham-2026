import serial

ports = [
    "/dev/cu.usbmodem1441201",
    "/dev/cu.usbmodem1441203"
]

for port in ports:
    try:
        ser = serial.Serial(
            port,
            19200,
            timeout=1
        )

        print("OK", port)

        ser.close()

    except Exception as e:
        print("NG", port, e)
