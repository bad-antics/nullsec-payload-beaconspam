"""BeaconSpam Engine"""
import json,random,string

class BeaconSpammer:
    def generate_ssids(self,count=10,style="random"):
        ssids=[]
        for _ in range(count):
            if style=="random":
                ssids.append("".join(random.choices(string.ascii_letters+string.digits,k=random.randint(5,20))))
            elif style=="funny":
                templates=["FBI Surveillance Van","Pretty Fly for a WiFi","Bill Wi the Science Fi",
                          "Wu-Tang LAN","The LAN Before Time","Drop It Like Its Hotspot",
                          "Loading...","Virus Distribution Center","Not Your WiFi"]
                ssids.append(random.choice(templates))
            elif style=="clone":
                bases=["Starbucks WiFi","attwifi","xfinitywifi","NETGEAR","linksys","HOME-"]
                ssids.append(random.choice(bases)+str(random.randint(100,999)))
        return ssids
    
    def build_beacon_params(self,ssid,channel=6,encryption="WPA2"):
        return {"ssid":ssid,"channel":channel,"encryption":encryption,
                "bssid":":".join(f"{random.randint(0,255):02X}" for _ in range(6))}
