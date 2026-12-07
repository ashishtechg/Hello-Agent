# Hello Agent Streamlit app

Streamlit frontend for the Hello Agent API. It supports multiple CSV uploads
and can also use the example datasets shipped with the backend.

## Run locally

Start the backend first by following its README, then in this directory run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

The app connects to `http://localhost:8000` by default. To use another backend
instance, set `BACKEND_API_URL` in the environment where Streamlit runs; the
backend URL is not exposed as an editable setting in the app. In Streamlit
Community Cloud, configure it as a secret:

```toml
BACKEND_API_URL = "https://your-backend.example.com"
```

The sidebar includes a password-style field for the backend's shared demo
access code. Set the same `DEMO_ACCESS_CODE` value in the backend environment;
the frontend sends the visitor-provided code as a bearer token over HTTPS.
Do not configure the model provider key in the frontend.

## Run frontend tests

The UI tests use Streamlit's `AppTest` and mock backend requests, so they do
not require a running backend or model API key. From this directory, run:

```powershell
python -m unittest discover -s tests -v
```
