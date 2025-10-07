# Google Cloud Authentication Required

## The Issue
The LLM integration needs Google Cloud authentication. You're getting this error:
```
Your default credentials were not found. To set up Application Default Credentials...
```

## Quick Fix: Run This Command

Open Command Prompt or PowerShell and run:

```bash
gcloud auth application-default login
```

This will:
1. Open a browser window
2. Ask you to log in to your Google account
3. Grant permissions to your Google Cloud project
4. Create local credentials that the script can use

## Step-by-Step Authentication

### Step 1: Install Google Cloud CLI (if not installed)
```bash
# Download from: https://cloud.google.com/sdk/docs/install
# Or install via pip:
pip install google-cloud-sdk
```

### Step 2: Run Authentication Command
```bash
gcloud auth application-default login
```

### Step 3: Complete Browser Authentication
1. A browser window will open automatically
2. Log in with your Google account (the same one used for your Google Cloud project)
3. Click "Allow" to grant permissions
4. The browser will show "Authentication complete"
5. Return to your terminal

### Step 4: Test Again
After authentication, run:
```bash
.\setup.bat
```
Then choose option 1 to test LLM integration

## What This Does
- Creates local credentials file that Google Cloud services can use
- Allows the LLM processor to access Google Gemini Flash API
- Only needs to be done once per computer

## Alternative: Service Account Key
If the above doesn't work, you can:
1. Create a service account in Google Cloud Console
2. Generate a JSON key file
3. Set environment variable:
   ```bash
   set GOOGLE_APPLICATION_CREDENTIALS="path\to\your\service-account-key.json"
   ```

## After Authentication Success
You should see proper LLM analysis like:
```
📧 Test Email 1:
   Subject: Exclusive Offer: Save 50% on Your Next Purchase!
   ✅ Analysis successful:
      Category: Promotions
      Summary: This email contains a promotional offer for 50% off purchases.
      Suggested Action: archive
```

## Quick Test Command
After authentication, you can test directly:
```bash
python test_llm_integration.py
```

The authentication is the final step needed to get the full LLM-powered Gmail management working! 🚀
