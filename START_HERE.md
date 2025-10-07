# 🚀 START HERE - How to Run the Application

## Step 1: Navigate to the Correct Folder

You need to be in the project folder. Open Command Prompt or PowerShell and navigate:

```bash
cd "C:\Users\Lenovo\Downloads\Gmail-Attachment-Downloader-with-Python-main\Gmail-Attachment-Downloader-with-Python-main\Gmail Attachment Downloader with Python"
```

**OR** easier: Open File Explorer, navigate to the folder, then:
- Hold `Shift` + Right-click in the folder
- Select "Open PowerShell window here" or "Open Command Prompt here"

## Step 2: Run the Setup Script

### Option A: Using Command Prompt
```bash
setup.bat
```

### Option B: Using PowerShell
```bash
.\setup.bat
```
**OR** for PowerShell script:
```bash
.\setup.ps1
```

### Option C: Manual Setup (Command Prompt)
```bash
set GCP_PROJECT_ID=newproject-fa93d
set GCP_REGION=us-central1
python run.py
```

## Step 3: Choose What to Run

After running the setup script, you'll see a menu:
- **1** - Test LLM integration (safe, no Gmail access)
- **2** - Run full system (analyze and manage Gmail)
- **3** - Download attachments only

## 📁 Your Project Folder Should Contain:
- setup.bat
- setup.ps1  
- run.py
- attachment.py
- credentials.json (you need to download this)
- And other Python files

## 🔧 If You Still Get Errors:

### "setup.bat not found":
- Make sure you're in the correct folder (see Step 1 above)
- Check that `setup.bat` file exists in the folder

### "credentials.json not found":
1. Go to: https://developers.google.com/gmail/api/quickstart/python
2. Click "Enable the Gmail API"
3. Download `credentials.json`
4. Place it in this folder

### "python not found":
- Make sure Python is installed: `python --version`
- If not installed, download from python.org

## 🎯 Quick Test:
1. Open Command Prompt in the project folder
2. Run: `setup.bat`
3. Choose option 1 to test LLM integration

You're all set! 🎉
