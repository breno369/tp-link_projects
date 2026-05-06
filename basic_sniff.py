import subprocess
import re
import time
import json
import threading
from datetime import datetime
from scapy.all import sniff, Dot11
from manuf import manuf

# ==============================
# CONFIG
# ==============================
TIMEOUT = 60
INTERFACE = None

devices = {}
parser = manuf.MacParser()

# ==============================
# STEP 1 — DETECT INTERFACE
# ==============================
def get_wifi_interface():
    result = subprocess.check_output("iw dev", shell=True).decode()
    interfaces = re.findall(r'Interface (\w+)', result)

    if not interfaces:
        raise Exception("Nenhuma interface Wi-Fi encontrada")

    return interfaces[0]


# ==============================
# STEP 2 — ENABLE MONITOR MODE
# ==============================
def enable_monitor_mode(iface):
    print(f"[INFO] Ativando modo monitor em {iface}...")

    subprocess.run(f"sudo ip link set {iface} down", shell=True)
    subprocess.run(f"sudo iw dev {iface} set type monitor", shell=True)
    subprocess.run(f"sudo ip link set {iface} up", shell=True)

    print("[OK] Modo monitor ativado")


# ==============================
# STEP 3 — VENDOR LOOKUP
# ==============================
def get_vendor(mac):
    try:
        return parser.get_manuf(mac)
    except:
        return "Unknown"


# ==============================
# STEP 4 — PACKET HANDLER
# ==============================
def packet_handler(pkt):
    if pkt.haslayer(Dot11):
        if pkt.type == 0 and pkt.subtype in [4, 8]:
            mac = pkt.addr2

            if not mac:
                return

            vendor = get_vendor(mac)

            if mac not in devices:
                devices[mac] = {
                    "vendor": vendor,
                    "first_seen": datetime.now(),
                    "last_seen": datetime.now(),
                    "count": 1
                }
                print(f"[NEW] {mac} ({vendor})")
            else:
                devices[mac]["last_seen"] = datetime.now()
                devices[mac]["count"] += 1


# ==============================
# STEP 5 — OFFLINE DETECTION
# ==============================
def check_offline():
    while True:
        now = datetime.now()

        for mac in list(devices.keys()):
            last_seen = devices[mac]["last_seen"]
            diff = (now - last_seen).seconds

            if diff > TIMEOUT:
                print(f"[OFFLINE] {mac}")
                del devices[mac]

        time.sleep(5)


# ==============================
# STEP 6 — SAVE JSON
# ==============================
def save_devices():
    while True:
        with open("devices.json", "w") as f:
            json.dump(devices, f, default=str, indent=4)
        time.sleep(10)


# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    try:
        INTERFACE = get_wifi_interface()
        print(f"[INFO] Interface detectada: {INTERFACE}")

        enable_monitor_mode(INTERFACE)

        # threads auxiliares
        threading.Thread(target=check_offline, daemon=True).start()
        threading.Thread(target=save_devices, daemon=True).start()

        print("[INFO] Iniciando captura...\n")
        sniff(iface=INTERFACE, prn=packet_handler, store=0)

    except Exception as e:
        print(f"[ERRO] {e}")
