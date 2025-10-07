# How to Run the LLM-Powered Gmail Management System

## Quick Start (Recommended)

### Step 1: Set Environment Variables
```bash
# On Windows Command Prompt:
set GCP_PROJECT_ID=newproject-fa93d
set GCP_REGION=us-central1

# On Windows PowerShell:
$env:GCP_PROJECT_ID="newproject-fa93d"
$env:GCP_REGION="us-central1"

# On Linux/Mac:
export GCP_PROJECT_ID="newproject-fa93d"
export GCP_REGION="us-central1"
```

### Step 2: Run the Easy Launcher
```bash
python run.py
```

Then choose option:
- **1** - Test LLM integration (safe, no Gmail access)
- **2** - Run full system (analyze and manage Gmail)
- **3** - Download attachments only (original functionality)

---

## Detailed Running Instructions

### Option A: Easy Way (Using run.py)
1. Open terminal/command prompt in this folder
2. Set environment variables (see Step 1 above)
3. Run: `python run.py`
4. Follow the menu prompts

### Option B: Manual Way

#### 1. Test LLM Integration Only
```bash
python test_llm_integration.py
```
- Tests Google Gemini Flash without accessing Gmail
- Safe for initial testing
- Verifies your Google Cloud setup

#### 2. Run Full System
```bash
python attachment.py
```
- Accesses your Gmail account
- Analyzes emails with AI
- Suggests actions (archive, delete, etc.)
- **Requires user confirmation** for all actions

#### 3. Download Attachments Only
```bash
python attachment.py
```
- When prompted for search query, use: `has:attachment`
- Skips LLM analysis
- Downloads attachments like the original script

---

## Common Search Queries to Try

When the script asks for a search query, try these:

### Safe Queries (Recommended for Testing)
- `from:newsletter` - Newsletter emails
- `is:unread` - Unread emails  
- `subject:test` - Emails with "test" in subject
- `newer_than:7d` - Emails from last 7 days

### Attachment Queries
- `has:attachment` - All emails with attachments
- `filename:pdf` - Emails with PDF attachments
- `filename:jpg OR filename:png` - Emails with images

### Management Queries
- `category:promotions` - Promotional emails
- `older_than:30d` - Old emails (good for cleaning)
- `is:read` - Already read emails

---

## Step-by-Step Running Example

### First Time Setup:
```bash
# 1. Set environment variables
set GCP_PROJECT_ID=newproject-fa93d
set GCP_REGION=us-central1

# 2. Test LLM integration first
python test_llm_integration.py

# 3. If test passes, run full system
python run.py
# Then choose option 2
```

### Typical Usage Session:
```bash
# Run the system
python run.py

# Choose option 2 (Full system)
# When prompted for search query, enter: from:newsletter

# The script will:
# 1. Find newsletter emails
# 2. Analyze each with AI
# 3. Show category, summary, and suggested action
# 4. Ask for confirmation before taking any action
# 5. Optionally download attachments
```

---

## What to Expect When Running

### During LLM Analysis:
- You'll see: "Analyzing email: '[subject]' with LLM..."
- Each email gets categorized (Promotions, Social, etc.)
- AI generates a one-sentence summary
- Suggested action appears (archive, delete, keep)

### User Confirmation:
```
Confirm action 'archive' for this email (Yes/No/Skip thread)? 
```
- **Yes** - Perform the suggested action
- **No** - Skip this email, move to next
- **Skip thread** - Skip entire conversation thread

### Attachment Download:
- Happens after email analysis
- You'll be asked: "Do you want to download attachments?"
- Only downloads from emails that have attachments

---

## Troubleshooting Running Issues

### "Module not found" errors:
```bash
pip install -r requirements.txt
```

### "GCP_PROJECT_ID not set":
- Make sure you set the environment variables
- Check spelling: `GCP_PROJECT_ID` not `GCP_PROJECTID`

### "credentials.json not found":
- Download from: https://developers.google.com/gmail/api/quickstart/python
- Place in same folder as attachment.py

### LLM not working:
- Run `python test_llm_integration.py` first
- Ensure Vertex AI API is enabled in Google Cloud Console
- Run `gcloud auth application-default login`

---

## Safety Notes

- ✅ **No automatic actions** - All actions require your confirmation
- ✅ **No data loss** - Emails are never deleted without explicit approval
- ✅ **Secure** - Uses official Google APIs with OAuth authentication
- ✅ **Logging** - All actions are logged for review

---

## Next Steps After Running

1. **Start with safe queries** like `from:newsletter`
2. **Review AI suggestions** before confirming actions
3. **Customize settings** in `config.py` if needed
4. **Set up automation rules** for recurring tasks

You're ready to intelligently manage your Gmail inbox! 🎉
