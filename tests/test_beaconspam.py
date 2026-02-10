import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_beaconspam.core import BeaconSpammer

class TestBeacon(unittest.TestCase):
    def test_random(self):
        b=BeaconSpammer()
        r=b.generate_ssids(5,"random")
        self.assertEqual(len(r),5)
    def test_funny(self):
        b=BeaconSpammer()
        r=b.generate_ssids(3,"funny")
        self.assertEqual(len(r),3)
    def test_params(self):
        b=BeaconSpammer()
        r=b.build_beacon_params("TestAP")
        self.assertEqual(r["ssid"],"TestAP")

if __name__=="__main__": unittest.main()
