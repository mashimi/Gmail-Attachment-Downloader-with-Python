# Install Google Cloud CLI on Windows

## Method 1: Download and Install (Recommended)

### Step 1: Download Google Cloud CLI
1. Go to: **https://cloud.google.com/sdk/docs/install#windows**
2. Click **"Download Google Cloud CLI"**
3. Select **"Windows"** and download the installer

### Step 2: Run the Installer
1. Double-click the downloaded `.exe` file
2. Follow the installation wizard
3. Keep all default settings
4. The installer will add `gcloud` to your PATH

### Step 3: Verify Installation
Open a **new** Command Prompt or PowerShell and run:
```bash
gcloud --version
```
You should see version information.

## Method 2: Using PowerShell (Alternative)

### Step 1: Download via PowerShell
```powershell
(New-Object Net.WebClient).DownloadFile("https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe", "$env:Temp\GoogleCloudSDKInstaller.exe")
```

### Step 2: Run Installer
```powershell
& "$env:Temp\GoogleCloudSDKInstaller.exe"
```

## Method 3: Using Chocolatey (If you have it)

If you have Chocolatey package manager:
```powershell
choco install gcloudsdk
```

## After Installation

### Step 1: Initialize Google Cloud CLI
Open a **new** Command Prompt or PowerShell and run:
```bash
gcloud init
```

### Step 2: Authenticate
```bash
gcloud auth application-default login
```

### Step 3: Test Authentication
```bash
gcloud auth list
```

## Quick Test After Installation

1. **Install Google Cloud CLI** using Method 1 above
2. **Open a new Command Prompt/PowerShell** (important!)
3. **Run authentication**:
   ```bash
   gcloud auth application-default login
   ```
4. **Test LLM integration**:
   ```bash
   .\setup.bat
   ```
   Choose option 1

## What to Expect After Installation

### After running `gcloud auth application-default login`:
1. A browser window will open
2. Log in with your Google account
3. Click "Allow" to grant permissions
4. Browser shows "Authentication complete"
5. Return to terminal

### After successful authentication:
Running the LLM test should show proper analysis:
```
📧 Test Email 1:
   Subject: Exclusive Offer: Save 50% on Your Next Purchase!
   ✅ Analysis successful:
      Category: Promotions
      Summary: This email contains a promotional offer for 50% off purchases.
      Suggested Action: archive
```

## Troubleshooting

### "gcloud command not found" after installation:
- **Close and reopen** your Command Prompt/PowerShell
- The PATH needs to be refreshed
- Or restart your computer

### Installation fails:
- Try running the installer as Administrator
- Check if you have sufficient disk space
- Ensure you're connected to the internet

### Still having issues:
You can use the service account method instead (see AUTHENTICATE_GOOGLE_CLOUD.md)

The Google Cloud CLI installation is the final step to get the LLM integration working! 🚀
