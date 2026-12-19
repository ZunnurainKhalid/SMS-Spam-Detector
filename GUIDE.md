# Step-by-Step Guide: Run, Upload to GitHub, Put Online

## Part A — Run the app on your laptop

1. Install Python 3.11 or newer from python.org (tick **Add Python to PATH**).
2. Extract the zip. Open the `sms-spam-detector` folder.
3. Click the address bar of File Explorer, type `powershell`, press Enter.
4. Install the libraries (needs internet, only once):

```powershell
python -m pip install -r requirements.txt
```

5. Train the model (about a minute):

```powershell
python train.py
```

6. Start the app:

```powershell
python -m streamlit run app.py
```

The browser opens at `http://localhost:8501`. Press `Ctrl+C` in PowerShell to stop.

## Part B — Upload to GitHub

Create a free account at https://github.com, then click **+** → **New repository**.
Name it `sms-spam-detector`, choose **Public**, do **not** add a README, click **Create repository**.

### Way 1: Website (easiest)

1. On the new repository page click **uploading an existing file**.
2. Open your project folder, press `Ctrl+A`, and drag everything (including the `data` folder) onto the page.
3. Do not upload `__pycache__`.
4. Click **Commit changes**.

### Way 2: Git commands

Install Git from https://git-scm.com, open PowerShell in the project folder and run these one by one.
Replace `YOUR-USERNAME`. The first time, set your name and email with `git config --global user.name` and `git config --global user.email`.

```powershell
git init
```

```powershell
git add .
```

```powershell
git commit -m "SMS spam detector project"
```

```powershell
git branch -M main
```

```powershell
git remote add origin https://github.com/YOUR-USERNAME/sms-spam-detector.git
```

```powershell
git push -u origin main
```

A browser window asks you to sign in to GitHub the first time.

## Part C — Put the web app online (free)

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **Create app** → deploy from a GitHub repository.
3. Repository: `YOUR-USERNAME/sms-spam-detector`, Branch: `main`, Main file: `app.py`.
4. Under **Advanced settings** choose Python **3.13**.
5. Click **Deploy** and wait a few minutes.
6. Copy the link (it ends in `.streamlit.app`).

The portal's example shows `vercel.app`, but Vercel is not built to run Streamlit apps.
Streamlit Community Cloud is the simple choice. If your teacher insists on Vercel, ask before the deadline.

## Part D — Submit

- **GitHub repository:** `https://github.com/YOUR-USERNAME/sms-spam-detector`
- **Web app:** your `.streamlit.app` link
- **Description box:** copy the text from `SUBMISSION.md`

## Common problems

| Problem | Fix |
|---|---|
| `python` is not recognized | Reinstall Python and tick **Add Python to PATH** |
| `No module named ...` | Run the install command from step A4 again |
| Model error after changing library versions | Run `python train.py` again |
| Online app shows an error | Check that `model.joblib` and `metrics.json` are on GitHub |
