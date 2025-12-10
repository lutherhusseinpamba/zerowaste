import requests
from requests.auth import HTTPBasicAuth
from django.conf import settings
import base64
from datetime import datetime

CONSUMER_KEY = settings.MPESA_CONSUMER_KEY
CONSUMER_SECRET = settings.MPESA_CONSUMER_SECRET
SHORTCODE = settings.MPESA_SHORTCODE
PASSKEY = settings.MPESA_PASSKEY
CALLBACK_URL = settings.MPESA_CALLBACK_URL

# Generate token
def get_access_token():
    url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    r = requests.get(url, auth=HTTPBasicAuth(CONSUMER_KEY, CONSUMER_SECRET))
    token = r.json()['access_token']
    return token

# STK Push function remains unchanged
def lipa_na_mpesa_timestamp():
    return datetime.now().strftime('%Y%m%d%H%M%S')

def stk_push(user_id, phone_number, amount, transaction_desc="Subscription"):
    token = get_access_token()
    timestamp = lipa_na_mpesa_timestamp()
    password_str = SHORTCODE + PASSKEY + timestamp
    password = base64.b64encode(password_str.encode('utf-8')).decode('utf-8')

    payload = {
        "BusinessShortCode": SHORTCODE,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone_number,
        "PartyB": SHORTCODE,
        "PhoneNumber": phone_number,
        "CallBackURL": CALLBACK_URL,
        "AccountReference": str(user_id),  # pass logged-in user id
        "TransactionDesc": transaction_desc
    }

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest",
        json=payload,
        headers=headers
    )

    try:
        return response.json()
    except Exception as e:
        print("Error parsing STK response:", e, response.text)
        return {"error": "Invalid response from M-Pesa"}

