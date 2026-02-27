import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
from config import SHEET_NAME

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

CREDS_FILE = "credentials.json"

def log_to_sheet(profile, result):

    creds = Credentials.from_service_account_file(
        CREDS_FILE,
        scopes=SCOPES
    )

    client = gspread.authorize(creds)
    sheet = client.open(SHEET_NAME).sheet1

    sheet.append_row([
        str(datetime.now()),
        profile["sector"],
        result["scheme_name"],
        result["eligibility_status"],
        result["risk_level"],
        ", ".join(result["qualification_gaps"]),
        result["confidence_score"]
    ])