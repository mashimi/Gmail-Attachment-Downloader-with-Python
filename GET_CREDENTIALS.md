# How to Download credentials.json - Step by Step

## Step 1: Go to the Gmail API Quickstart Page

Open your browser and go to:
**https://developers.google.com/gmail/api/quickstart/python**

## Step 2: Enable the Gmail API

1. Click the blue **"Enable the Gmail API"** button
2. You'll be redirected to the Google Cloud Console

## Step 3: Configure OAuth Consent Screen

1. **Select User Type**: Choose "External" (for personal use)
2. **App Information**:
   - App name: "Gmail Manager" (or any name you prefer)
   - User support email: Your email address
   - Developer contact information: Your email address
3. Click **"Save and Continue"**

## Step 4: Add Scopes

1. You'll see a list of scopes - these are already pre-selected for Gmail API
2. Click **"Save and Continue"** (no changes needed here)

## Step 5: Add Test Users (Important!)

1. Click **"Add Users"**
2. Enter your email address
3. Click **"Save"**
4. Click **"Save and Continue"**

## Step 6: Create OAuth 2.0 Client ID

1. Go to **"Credentials"** in the left sidebar
2. Click **"Create Credentials"** at the top
3. Select **"OAuth client ID"**

## Step 7: Select Application Type

1. **Application type**: Select **"Desktop application"**
   - This is the "Desktop app" option
2. **Name**: Give it a name like "Gmail Manager Desktop"
3. Click **"Create"**

## Step 8: Download credentials.json

1. A popup will appear with your Client ID and Client Secret
2. Click the **download icon** (📥) on the right side
3. Save the file as **"credentials.json"**
4. Place this file in your project folder

## Step 9: Final Setup

After downloading credentials.json to your project folder, run:
```bash
.\setup.bat
```

## 📋 Quick Checklist:

- [ ] Go to https://developers.google.com/gmail/api/quickstart/python
- [ ] Click "Enable the Gmail API"
- [ ] Configure OAuth consent screen
- [ ] Add yourself as test user
- [ ] Create OAuth client ID
- [ ] Select "Desktop application" as application type
- [ ] Download credentials.json
- [ ] Place credentials.json in project folder
- [ ] Run .\setup.bat

## 🔍 Where to Find "Desktop Application" Option:

When creating OAuth client ID, you'll see these options:
- Web application
- Android
- iOS
- **Desktop application** ⬅️ SELECT THIS ONE
- TV and Limited Input devices
- Universal Windows Platform (UWP)

## 🎯 After Success:

Once credentials.json is in your folder, running `.\setup.bat` will:
1. Set environment variables
2. Check for credentials.json ✅
3. Show you the menu to choose what to run

You're almost there! Just need to complete the Google Cloud setup to get that credentials.json file. 🚀
