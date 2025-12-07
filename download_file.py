from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
import io
import os
from dotenv import load_dotenv
from googleapiclient.http import MediaIoBaseDownload

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
creds = Credentials.from_service_account_file(os.getenv("GOOGLE_SERVICE_ACCOUNT"), scopes=SCOPES)

service = build('drive', 'v3', credentials=creds)

def download_file(file_id, file_name):
    request = service.files().get_media(fileId=file_id)
    fh = io.FileIO(file_name, 'wb')
    downloader = MediaIoBaseDownload(fh, request)

    done = False
    while not done:
        status, done = downloader.next_chunk()
        print(f"Baixando... {int(status.progress() * 100)}%")

