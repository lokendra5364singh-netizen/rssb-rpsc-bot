import os
import re
import ssl
import json
import time
import requests
from requests.adapters import HTTPAdapter
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BOT_TOKEN = "9204733438:AAHlY3wfUuhPvPdOLiGnJt_TuZZCL2TMCw0"
CHAT_ID = "@GkGajanandSir"
JOIN_LINK = "टेलीग्राम से जुड़े\nhttps://t.me/GkGajanandsir"
CHECK_INTERVAL = 20

HISTORY_FILE = "sent_updates.json"

URLS_TO_MONITOR = [
    {"name": "RSSB (राजस्थान कर्मचारी चयन बोर्ड)", "url": "https://rssb.rajasthan.gov.in/news"},
    {"name": "RSSB प्रश्न पत्र / उत्तर कुंजी", "url": "https://rssb.rajasthan.gov.in/questionpaper"},
    {"name": "RPSC (राजस्थान
