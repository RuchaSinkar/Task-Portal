
import threading
import time
from datetime import datetime
from pathlib import Path

import os
import json

import openpyxl
from openpyxl.styles import Font, PatternFill

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

CREDENTIALS_FILE = BASE_DIR / "credentials.json"
GMAIL_CREDENTIALS_JSON = os.getenv("GMAIL_CREDENTIALS_JSON")
TOKEN_FILE = BASE_DIR / "token.json"
EXCEL_FILE = BASE_DIR / "gmail_emails.xlsx"
CHECKPOINT_FILE = BASE_DIR / "last_check.txt"

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
CHECK_INTERVAL = 600

# Scheduler controls
scheduler_thread = None
stop_event = threading.Event()

# Prevent two Gmail checks from running simultaneously
check_lock = threading.Lock()

# Information displayed on the website
status = {
    "last_checked": None,
    "total_emails": 0,
    "new_emails": 0,
    "last_error": None
}


# --------------------------------------------------
# GMAIL CONNECTION
# --------------------------------------------------



def connect_gmail():

    credentials = None
    gmail_token_json = os.getenv("GMAIL_TOKEN_JSON")

    # Render: load Gmail authorization from environment variable
    if gmail_token_json:
        token_data = json.loads(gmail_token_json)
        credentials = Credentials.from_authorized_user_info(
            token_data, SCOPES
        )

    # Local setup: load token from file
    elif TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

    if credentials and not credentials.valid:

        if credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            raise RuntimeError(
                "Gmail authorization expired. Reauthorize Gmail locally."
            )

    if not credentials:
        if not CREDENTIALS_FILE.exists():
            raise FileNotFoundError(
                f"Gmail credentials not found: {CREDENTIALS_FILE}"
            )

        flow = InstalledAppFlow.from_client_secrets_file(
            str(CREDENTIALS_FILE), SCOPES
        )
        credentials = flow.run_local_server(port=0)

    TOKEN_FILE.write_text(
        credentials.to_json(), encoding="utf-8"
    )

    return build("gmail", "v1", credentials=credentials)

# --------------------------------------------------
# EMAIL EXTRACTION AND EXCEL GENERATION
# --------------------------------------------------

def read_emails():

    # Prevent overlapping checks
    with check_lock:

        service = connect_gmail()
        check_started = int(time.time())

        # Open existing Excel or create a new one
        if EXCEL_FILE.exists():

            wb = openpyxl.load_workbook(EXCEL_FILE)
            ws = wb.active

        else:

            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Gmail Emails"

            ws.append([
                "Entry ID",
                "From",
                "Subject",
                "Received Date",
                "Day",
                "Received Time"
            ])

            for cell in ws[1]:
                cell.font = Font(bold=True, color="FFFFFF")
                cell.fill = PatternFill(
                    start_color="1F4E78",
                    end_color="1F4E78",
                    fill_type="solid"
                )

        # Read existing Gmail IDs to prevent duplicates
        existing_ids = {
            str(row[0])
            for row in ws.iter_rows(min_row=2, values_only=True)
            if row[0]
        }

        # First run: import 10 recent emails.
        # Later runs: import emails received after the checkpoint.
        if CHECKPOINT_FILE.exists():

            last_check = int(
                CHECKPOINT_FILE.read_text(encoding="utf-8").strip()
            )

            query = f"after:{last_check}"
            max_results = 500

        else:

            query = None
            max_results = 10

        response = service.users().messages().list(
            userId="me",
            labelIds=["INBOX"],
            q=query,
            maxResults=max_results
        ).execute()

        messages = response.get("messages", [])
        new_count = 0

        for message in messages:

            email_id = message["id"]

            if email_id in existing_ids:
                continue

            details = service.users().messages().get(
                userId="me",
                id=email_id,
                format="metadata",
                metadataHeaders=["Subject", "From"]
            ).execute()

            headers = details.get("payload", {}).get("headers", [])

            subject = next(
                (
                    h["value"] for h in headers
                    if h["name"].lower() == "subject"
                ),
                "(No Subject)"
            )

            sender = next(
                (
                    h["value"] for h in headers
                    if h["name"].lower() == "from"
                ),
                "(Unknown Sender)"
            )

            received_time = datetime.fromtimestamp(
                int(details["internalDate"]) / 1000
            )

            ws.append([
                email_id,
                sender,
                subject,
                received_time.strftime("%Y-%m-%d"),
                received_time.strftime("%A"),
                received_time.strftime("%H:%M:%S")
            ])

            existing_ids.add(email_id)
            new_count += 1

        # Adjust Excel column widths
        for column in ws.columns:

            max_length = max(
                len(str(cell.value or "")) for cell in column
            )

            ws.column_dimensions[
                column[0].column_letter
            ].width = min(max_length + 3, 50)

        # Save Excel before updating checkpoint
        wb.save(EXCEL_FILE)

        CHECKPOINT_FILE.write_text(
            str(check_started), encoding="utf-8"
        )

        # Update website status
        status["last_checked"] = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        status["total_emails"] = ws.max_row - 1
        status["new_emails"] = new_count
        status["last_error"] = None

        return {
            "new_emails": new_count,
            "total_emails": ws.max_row - 1,
            "excel_file": str(EXCEL_FILE)
        }


# --------------------------------------------------
# BACKGROUND SCHEDULER
# --------------------------------------------------

def scheduler_loop():

    while not stop_event.is_set():

        try:
            read_emails()

        except Exception as error:
            status["last_error"] = str(error)
            print("Gmail scheduler error:", error)

        # Wait 10 minutes, or stop immediately if requested
        stop_event.wait(CHECK_INTERVAL)


def start_scheduler():

    global scheduler_thread

    if scheduler_thread and scheduler_thread.is_alive():
        return False

    stop_event.clear()

    scheduler_thread = threading.Thread(
        target=scheduler_loop,
        daemon=True
    )

    scheduler_thread.start()

    return True


def stop_scheduler():

    if scheduler_thread and scheduler_thread.is_alive():
        stop_event.set()
        return True

    return False


# --------------------------------------------------
# WEBSITE STATUS
# --------------------------------------------------

def get_status():

    running = (
        scheduler_thread is not None
        and scheduler_thread.is_alive()
        and not stop_event.is_set()
    )

    total_emails = status["total_emails"]

    if EXCEL_FILE.exists():
        try:
            wb = openpyxl.load_workbook(
                EXCEL_FILE, read_only=True
            )
            total_emails = max(wb.active.max_row - 1, 0)
            wb.close()
        except Exception:
            pass

    return {
        "running": running,
        "last_checked": status["last_checked"],
        "total_emails": total_emails,
        "new_emails": status["new_emails"],
        "last_error": status["last_error"]
    }


def check_now():

    return read_emails()


def get_excel_path():

    return EXCEL_FILE


# --------------------------------------------------
# STANDALONE EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    print("Starting Gmail scheduler...")
    start_scheduler()

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        stop_scheduler()
        print("Gmail scheduler stopped.")
