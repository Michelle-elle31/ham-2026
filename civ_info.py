import serial.tools.list_ports

for p in serial.tools.list_ports.comports():
    print("DEVICE :", p.device)
    print("DESC   :", p.description)
    print("HWID   :", p.hwid)
    print()
