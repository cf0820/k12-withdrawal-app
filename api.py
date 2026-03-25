import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

# Aeries API connection handler

def get_student(schoolcode, stu_id):
    API_BASE_URL = os.getenv('API_BASE_URL')
    API_KEY = os.getenv('API_KEY')
    # build the endpoint
    ENDPOINT = f"schools/{schoolcode}/students/{stu_id}"
    # full URL
    url = f"{API_BASE_URL}{ENDPOINT}"
    #  headers
    headers = {
        "Aeries-Cert": f"{API_KEY}",
        "Accept": "application/json"
    }
    # make the request
    response = requests.get(url, headers=headers)

    # check response and get needed info
    if response.status_code == 200:
        data = response.json()
        if not data:
            return None
        return data[0]
    elif response.status_code == 404:
        return None
    else:
        response.raise_for_status()
