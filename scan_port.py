import socket

target = "" #ใส่เป้าหมายที่นี้เลย
ports = [22, 80, 443, 3306] #อยากให้หาPorts ไรก็ใส่ไป

print(f"กำลังสแกนเป้าหมาย: {target}... ")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"[*] พอร์ต {port} : เปิดอยู่ (OPEN)")
    else:
        print(f"[ ] พอร์ต {port} : ปิด (CLOSED)")
        
    s.close()



