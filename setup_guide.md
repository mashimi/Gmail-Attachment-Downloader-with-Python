# Quick Setup Guide for LLM-Powered Gmail Management

This guide will help you set up the enhanced Gmail management system with LLM integration in just a few steps.

## 🚀 Quick Start (5 Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Up Gmail API
1. Go to [Google Developers Console](https://developers.google.com/gmail/api/quickstart/python)
2. Click "Enable the Gmail API" 
3. Download `credentials.json` and place it in this folder

### Step 3: Set Up Google Cloud for LLM
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create or select a project
3. Enable "Vertex AI API"
4. Run authentication:
   ```bash
   gcloud auth application-default login
   ```

### Step 4: Set Environment Variables
```bash
# On Linux/Mac
export GCP_PROJECT_ID="newproject-fa93d"
export GCP_REGION="us-central1"

# On Windows (Command Prompt)
set GCP_PROJECT_ID=newproject-fa93d
set GCP_REGION=us-central1

# On Windows (PowerShell)
$env:GCP_PROJECT_ID="newproject-fa93d"
$env:GCP_REGION="us-central1"
```

### Step 5: Test Your Setup
```bash
# Test LLM integration (no Gmail access needed)
python test_llm_integration.py

# Run the full application
python attachment.py
```

## 🔧 Detailed Setup Instructions

### Finding Your GCP Project ID
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Your Project ID is shown in the top navigation bar
3. Or go to "IAM & Admin" > "Settings" to see your Project ID

### Gmail API Setup Details
1. When enabling the Gmail API, select "Desktop app" as the application type
2. Download the `credentials.json` file
3. Place it in the same folder as `attachment.py`
4. The first time you run the script, it will open a browser for authentication
5. A `token.json` file will be created for future use

### Authentication Methods
**Option A: Google Cloud CLI (Recommended)**
```bash
pip install google-cloud-sdk
gcloud auth application-default login
```

**Option B: Service Account Key**
1. Create a service account in Google Cloud Console
2. Generate and download a JSON key file
3. Set environment variable:
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/service-account-key.json"
   ```

## 🧪 Testing Your Setup

### Test 1: LLM Integration Only
```bash
python test_llm_integration.py
```
This tests the Google Gemini Flash integration without accessing your Gmail.

### Test 2: Full System Test
```bash
python attachment.py
```
When prompted for a search query, try:
- `from:newsletter` - Test with newsletter emails
- `subject:test` - Test with emails containing "test" in subject
- `is:unread` - Test with unread emails

## 🛠️ Troubleshooting Common Issues

### "GCP_PROJECT_ID not set"
- Set the environment variable as shown in Step 4
- Make sure you're using the correct Project ID from Google Cloud Console

### "Failed to initialize Vertex AI"
- Ensure Vertex AI API is enabled in your Google Cloud project
- Run `gcloud auth application-default login` to authenticate
- Check your internet connection

### Gmail Authentication Issues
- Delete `token.json` and run the script again
- Ensure `credentials.json` is in the correct folder
- Check that you selected "Desktop app" when setting up Gmail API

### Module Not Found Errors
```bash
pip install --upgrade -r requirements.txt
```

## ⚙️ Configuration Options

### Customizing LLM Behavior
Edit `config.py` to:
- Change email categories
- Modify automation rules
- Adjust LLM prompts
- Enable/disable features

### Example: Enable Auto-Archiving
In `config.py`, change:
```python
"auto_archive_promotions": {
    "enabled": True,  # Changed from False to True
    # ... rest of config
}
```

### Dry Run Mode
For testing without making changes, in `config.py` set:
```python
"dry_run_mode": True
```

## 📋 Usage Examples

### Basic Email Management
```bash
python attachment.py
# Enter: from:newsletter
# Review LLM suggestions and confirm actions
```

### Download Attachments Only
```bash
python attachment.py
# Enter: has:attachment
# Skip LLM analysis, download attachments only
```

### Batch Processing
The script processes emails one by one with confirmation. For batch processing, you can modify the confirmation logic in `attachment.py`.

## 🔒 Security Notes

- The script requires explicit user confirmation for all actions
- No emails are automatically deleted or archived
- All Gmail access uses OAuth 2.0 authentication
- LLM processing happens through secure Google Cloud APIs

## 📞 Getting Help

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all environment variables are set
3. Ensure all APIs are enabled in Google Cloud Console
4. Check the log file `gmail_manager.log` for detailed error messages

## 🎯 Next Steps After Setup

1. **Test with safe queries first**: `from:newsletter` or `is:unread`
2. **Review LLM suggestions** before confirming any actions
3. **Customize the configuration** in `config.py` to match your preferences
4. **Set up automation rules** for recurring email management tasks

You're now ready to intelligently manage your Gmail inbox with AI-powered assistance! 🎉
