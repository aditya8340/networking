import socket
import json
"""

.accept() --> used by server
AF_INET ---> for ipv4
SOCK_STREAM --> TCP connection

Decodio Application Protocol
        ↓
JSON messages
        ↓
TCP transport
        ↓
IP network


Layer 7	Decodio JSON protocol
Layer 6	Data formatting (JSON parsing)
Layer 5	Session maintained by TCP
Layer 4	TCP connection (port 12345)
Layer 3	IP communication between laptops
Layer 2	Ethernet / WiFi
Layer 1	physical link
"""
HOST = "192.168.1.14"
PORT = 12345


def recv_data():
    buffer = ""
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("connection succesfull")

        while True:
            data = s.recv(4096)

            if not data:
                break
            
            buffer += data.decode("utf-8", errors="ignore")

            # print(data.decode("utf-8", errors='ignore'))
            parts = buffer.split("}{")

            for i in range(len(parts) - 1):
                msg = parts[i]

                if not msg.startswith("{"):
                    msg = "{"  + msg
                if not msg.endswith("}"):
                    msg = msg + "}"
                
                # parser parameters
                try:
                    obj = json.loads(msg)

                    # fill parameters

                    print(
                        f"DeviceId: {device_id} | "
                        f"Alias: {device_alias} | "
                        f"StreamId: {stream_id} | "
                        f"Protocol: {protocol} | "
                        f"Power: {power} dBm | "
                        f"Status: {channel_status} | "
                        f"Running: {running} | "
                        f"Disabled: {disabled} | "
                        f"Lock: {lock} | "
                        f"ModeId: {mode_id} | "
                        f"SR: {sample_rate} | "
                        f"Reason: {reason} | "
                        f"Label: {label} | "
                        f"Position: {position} | "
                        f"Time: {timestamp} | "
                        f"UUID: {uuid} | "
                        f"Version: {version} | "
                        f"Command: {command} | "
                        f"Color: {color} | "
                        f"Notes: {notes}"
                        )
                    # saving into a file 
                    try:
                        with open("decodio_recv_data.txt", 'a') as f:
                            f.write(f"DeviceId: {device_id} | "
                            f"Alias: {device_alias} | "
                            f"StreamId: {stream_id} | "
                            f"Protocol: {protocol} | "
                            f"Power: {power} dBm | "
                            f"Status: {channel_status} | "
                            f"Running: {running} | "
                            f"Disabled: {disabled} | "
                            f"Lock: {lock} | "
                            f"ModeId: {mode_id} | "
                            f"SR: {sample_rate} | "
                            f"Reason: {reason} | "
                            f"Label: {label} | "
                            f"Position: {position} | "
                            f"Time: {timestamp} | "
                            f"UUID: {uuid} | "
                            f"Version: {version} | "
                            f"Command: {command} | "
                            f"Color: {color} | "
                            f"Notes: {notes}\n"
                            )   
                    except Exception as e:
                        print("unable write the data the data")
                    
                except Exception as e:
                    print("oops error")

            buffer = parts[-1]



                

if __name__ == "__main__":
    recv_data()
