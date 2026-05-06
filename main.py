import network
import time

SSID = "Dharmin"
PASSWORD = "dharmin1234@"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

while not wlan.isconnected():
    time.sleep(1)

print("Connected to WiFi, IP Address:", wlan.ifconfig()[0])
