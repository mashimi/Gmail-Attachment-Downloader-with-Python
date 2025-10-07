# Visual Guide: How to Download credentials.json

## Step-by-Step with Exact Button Locations

### Step 1: After Creating OAuth Client ID

After you select "Desktop application" and click "Create", you'll see this screen:

```
┌─────────────────────────────────────────┐
│ OAuth client created                     │
├─────────────────────────────────────────┤
│ Your Client ID                           │
│ 123456789-abcdefghijklmnop.apps.google..│
│                                         │
│ Your Client Secret                      │
│ GOCSPX-abcdefghijklmnopqrstuvwxyz       │
│                                         │
│ [DOWNLOAD JSON]  [OK]                   │
└─────────────────────────────────────────┘
```

**Click the "DOWNLOAD JSON" button** - this downloads credentials.json

### Step 2: What the Download Button Looks Like

The download button typically appears as:
- **A download icon** (📥 or ⬇️)
- **Text saying "DOWNLOAD JSON"**
- Usually on the right side of the popup

### Step 3: Save the File

1. Your browser will ask where to save the file
2. **Save it as**: `credentials.json`
3. **Save location**: Your project folder (same folder as setup.bat)

### Step 4: Verify the File

After downloading, your project folder should contain:
```
📁 Gmail Attachment Downloader with Python/
├── 📄 setup.bat
├── 📄 credentials.json  ⬅️ NEW FILE
├── 📄 attachment.py
├── 📄 run.py
└── ... other files
```

## 🔍 Exact Steps in Google Cloud Console:

1. **Credentials page** → "Create Credentials" → "OAuth client ID"
2. **Select**: "Desktop application"
3. **Click**: "Create"
4. **Look for the popup** with your Client ID and Client Secret
5. **Find the download button** - it's usually a blue button with download icon
6. **Click download** and save as credentials.json

## 🎯 If You Don't See the Download Button:

Sometimes you need to:
1. Go to **Credentials** page
2. Find your OAuth 2.0 Client ID (the one you just created)
3. Click the **download icon** (📥) next to it
4. Save as credentials.json

## 📁 What credentials.json Should Look Like:

The file should contain something like:
```json
{
  "installed": {
    "client_id": "123456789-abcdefghijklmnop.apps.googleusercontent.com",
    "project_id": "your-project-id",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_secret": "GOCSPX-abcdefghijklmnopqrstuvwxyz",
    "redirect_uris": ["http://localhost"]
  }
}
```

## ✅ Final Check:

After downloading, run this command to check:
```bash
dir credentials.json
```
You should see the file listed.

Then run:
```bash
.\setup.bat
```

The setup should now work and show you the menu options! 🚀
