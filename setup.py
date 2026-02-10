from setuptools import setup,find_packages
setup(name="nullsec-payload-beaconspam",version="2.0.0",author="bad-antics",description="WiFi beacon frame spam and fake AP generation",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
