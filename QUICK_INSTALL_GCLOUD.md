# 🚀 Quick Install: Google Cloud CLI

## Step 1: Download the Installer

1. **Open your web browser**
2. **Go to this exact URL**: 
   ```
   https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe
   ```
3. **Save the file** when your browser asks

## Step 2: Run the Installer

1. **Go to your Downloads folder**
2. **Double-click** `GoogleCloudSDKInstaller.exe`
3. **Click "Yes"** if asked for administrator permissions
4. **Follow the installer** - just click "Next" for all options
5. **Wait for installation to complete**

## Step 3: Test Installation

**Close your current PowerShell window** and open a **new one**, then run:
```powershell
gcloud --version
```

You should see version information like:
```
Google Cloud SDK 123.0.0
```

## Step 4: Authenticate

In the **new** PowerShell window, run:
```powershell
gcloud auth application-default login
```

This will open a browser window where you:
1. **Log in** with your Google account
2. **Click "Allow"** to grant permissions
3. **Wait for "Authentication complete"** message

## Step 5: Final Test

Go back to your project folder and run:
```powershell
cd "C:\Users\Lenovo\Downloads\Gmail-Attachment-Downloader-with-Python-main\Gmail-Attachment-Downloader-with-Python-main\Gmail Attachment Downloader with Python"
.\setup.bat
```

Choose option 1 - the LLM test should now work properly!

## 🔧 If Still Not Working:

### Try restarting your computer after installation
### Or use the manual download:
1. Go to: https://cloud.google.com/sdk/docs/install#windows
2. Click "Download for Windows"
3. Run the downloaded installer

## 🎯 What You'll See After Success:

```
📧 Test Email 1:
   Subject: Exclusive Offer: Save 50% on Your Next Purchase!
   ✅ Analysis successful:
      Category: Promotions
      Summary: This email contains a promotional offer for 50% off purchases.
      Suggested Action: archive
```

The Google Cloud CLI installation is the **final step**! Once installed, everything will work perfectly. 🎉
