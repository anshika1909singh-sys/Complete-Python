"""
APIs - APIs (Application Programming Interace) is a third party service which is used for fetching data from other sources.
"""

# requests is a popular and common api in python
# to install this package we can run pip install requests

# json is used for communicating between different devices by using any language

import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://www.google.com/search?q=" + sys.argv[1])
print(response.status_code)
print(response.headers.get("Content-Type"))
print(response.text[:500])