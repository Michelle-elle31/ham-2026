import serial

ports = [
    "/dev/cu.usbmodem1441201",
    "/dev/cu.usbmodem1441203"
]

for p in ports:

    try:
        ser = serial.Serial(
            p,
            19200,
            timeout=1
        )

        print(
            "OPEN OK:",
            p
        )

        ser.close()

    except Exception as e:

        print(
            "NG:",
            p,
            e
        )
