# Defence Focus Club — Streamlit app

The original static DFC pages remain unchanged. This repository now also contains a Streamlit application in `app.py`.

## Run locally

```powershell
pip install -r requirements.txt
$env:DFC_ADMIN_PASSWORD="choose-a-strong-password"
streamlit run app.py
```

## Deploy with Streamlit Community Cloud

Create a Streamlit app using this repository, branch `main`, and entrypoint `app.py`. In App settings → Secrets, add:

```toml
DFC_ADMIN_PASSWORD = "use-a-long-unique-password"
```

## Features

Home, About, Vision & Mission, Activities, Events, Services, Executive Committee and Noticeboard pages; password-protected admin content management; create/delete announcements, events, activities, services and team entries; edit About/Vision/Mission; JSON backup and restore.

## Persistence

Content is stored in `data/site_data.json`. This is suitable for local use, but Streamlit Community Cloud's local filesystem is not guaranteed to persist across restarts or redeployments. Use backups or connect a persistent database for production. Never commit admin passwords.
