import serial

PORTS = [
    "/dev/cu.usbmodem1441201",
    "/dev/cu.usbmodem1441203",
]

BAUDS = [
    4800,
    9600,
    19200,
    38400,
    57600,
    115200,
]

# IC-705(A4h)へ周波数問い合わせ
QUERY = bytes([
    0xFE, 0xFE,
    0xA4,  # IC-705
    0xE0,  # PC
    0x03,  # 周波数読出し
    0xFD
])

for port in PORTS:

    print()
    print("PORT =", port)

    for baud in BAUDS:

        try:

            ser = serial.Serial(
                port,
                baud,
                timeout=1
            )

            ser.write(QUERY)

            data = ser.read(100)

            ser.close()

            if data:

                print(
                    "FOUND",
                    baud,
                    data.hex()
                )

            else:

                print(
                    "NO DATA",
                    baud
                )

        except Exception as e:

            print(
                "ERROR",
                baud,
                e
            )
