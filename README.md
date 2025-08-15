
# Image to Text (GCP Vision + Cloud Run)

A tiny Flask app that extracts text from images using **Google Cloud Vision API**, and runs on **Cloud Run**.

## 1) Local Run (Windows PowerShell)

1. Create a service account key in the Google Cloud Console (IAM & Admin → Service Accounts → Keys → JSON), download it as `service_account.json` and place it in this folder.
2. Enable the APIs and billing on your project: Vision API + Cloud Run.
3. In this folder, run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Point the SDK to your key (only for local run)
$env:GOOGLE_APPLICATION_CREDENTIALS = "$PWD\service_account.json"

# Start the app
python app.py
```

4. Open http://127.0.0.1:8080 and upload an image with text.

> If `python` isn't found, use your full path (example):
> `"C:\Users\vijay\AppData\Local\Programs\Python\Python313\python.exe" -m venv .venv`
> and likewise for other commands.

## 2) Deploy to Cloud Run (no key file needed in the container)

> Prereqs: Install the gcloud CLI and log in: `gcloud init`

```powershell
# Set your project and region
gcloud config set project YOUR_PROJECT_ID
gcloud config set run/region asia-south1

# Enable required services
gcloud services enable run.googleapis.com vision.googleapis.com cloudbuild.googleapis.com

# Build and push the image
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/image-text-app

# Deploy (allow public access for demo)
gcloud run deploy image-text-app --image gcr.io/YOUR_PROJECT_ID/image-text-app --allow-unauthenticated
```

- After deploy, gcloud prints a **Service URL** like `https://image-text-app-xxxxx-uc.a.run.app`.
- Open it, upload an image, and you’ll get the extracted text as JSON.

### Notes
- On Cloud Run, the app uses the service account attached to the service via **Application Default Credentials**. You normally do **not** copy `service_account.json` into the container.
- If you get a `PERMISSION_DENIED` from Vision, ensure the **Vision API is enabled** and the project has **billing enabled**.

## 3) Quick Troubleshooting

- **ModuleNotFoundError: No module named 'flask'** → Run `pip install -r requirements.txt` inside your virtual environment.
- **'python' not found** → Fix PATH or use your full Python path.
- **403 or PERMISSION_DENIED** → Enable the Vision API and billing; redeploy the service after enabling.
- **Port already in use** → Change `PORT` env var or stop other processes on 8080.
- **Windows execution policy blocks venv activation** → In PowerShell (as admin): `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
