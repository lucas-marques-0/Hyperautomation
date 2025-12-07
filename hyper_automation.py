from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
from googleapiclient.http import MediaIoBaseDownload
from agent import analisar_arquivo
from send_email import send_email
import io
import os
from dotenv import load_dotenv

load_dotenv()

# ---------- CONFIG GOOGLE DRIVE ----------
SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
creds = Credentials.from_service_account_file(
    os.getenv("GOOGLE_SERVICE_ACCOUNT"), scopes=SCOPES
)
drive = build('drive', 'v3', credentials=creds)

FOLDER_ID = os.getenv("GOOGLE_FOLDER_ID")

# ---------- FUNÇÃO PARA BAIXAR ----------
def baixar_arquivo(file_id, file_name):
    request = drive.files().get_media(fileId=file_id)
    fh = io.FileIO(file_name, 'wb')
    downloader = MediaIoBaseDownload(fh, request)

    done = False
    while not done:
        status, done = downloader.next_chunk()
        print(f"Baixando {file_name}: {int(status.progress() * 100)}%")

# ---------- INÍCIO DO PROCESSO ----------
print("Lendo arquivos da pasta...")

files = drive.files().list(
    q=f"'{FOLDER_ID}' in parents",
    fields="files(id, name)"
).execute().get('files', [])

for f in files:
    print(f"Encontrado: {f['name']}")

    # Baixa o arquivo
    baixar_arquivo(f['id'], f['name'])

    # Analisa o arquivo com IA
    analise = analisar_arquivo(f['name'])

    # Envia a resposta por e-mail
    email = os.getenv("EMAIL_USER")

    send_email(
        to_email=email,
        subject=f"Análise automática: {f['name']}",
        body=analise,
        attachment_path=f['name']
    )

print("Processo concluído!")
