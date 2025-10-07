# LLM-Powered Gmail Management System

This enhanced script not only downloads Gmail attachments but also integrates with Google Gemini Flash LLM to provide intelligent email analysis, categorization, summarization, and automated inbox management.

## Features

- **Attachment Download**: Original functionality to download attachments from Gmail
- **LLM Email Analysis**: Uses Google Gemini Flash to analyze email content
- **Smart Categorization**: Automatically categorizes emails (Promotions, Social, Financial, Important, Newsletter, Spam, Personal)
- **Email Summarization**: Generates one-sentence summaries of emails
- **Action Suggestions**: Recommends actions like archive, delete, keep, or label
- **Safe Automation**: User confirmation required before performing any actions
- **Backward Compatibility**: Maintains all original attachment download features

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install EZGmail google-cloud-aiplatform vertexai
```

### 2. Gmail API Setup

1. Go to [Google Developers Console](https://developers.google.com/gmail/api/quickstart/python)
2. Click "Enable the Gmail API" button
3. Select "Desktop app" as OAuth Client in the second step
4. Download `credentials.json` and place it in your project root directory

The first time you run the script, it will open a browser window asking you to log in to your Gmail account and allow access. A `token.json` file will be generated for future use.

### 3. Google Cloud Setup (for LLM Features)

1. **Create a Google Cloud Project**:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select an existing one

2. **Enable Vertex AI API**:
   - In your Google Cloud project, enable the Vertex AI API
   - Search for "Vertex AI API" and enable it

3. **Authentication**:
   - Install Google Cloud CLI: `pip install google-cloud-sdk`
   - Authenticate: `gcloud auth application-default login`
   - This creates credentials that the script can automatically use

4. **Set Environment Variables**:
   ```bash
   export GCP_PROJECT_ID="newproject-fa93d"
   export GCP_REGION="us-central1"  # Or your preferred region
   ```

   On Windows (Command Prompt):
   ```cmd
   set GCP_PROJECT_ID=newproject-fa93d
   set GCP_REGION=us-central1
   ```

   On Windows (PowerShell):
   ```powershell
   $env:GCP_PROJECT_ID="newproject-fa93d"
   $env:GCP_REGION="us-central1"
   ```

## Usage

### Basic Usage (Original Functionality)

```bash
python attachment.py
```

The script will:
1. Ask for a search query (e.g., "from:newsletter", "subject:report")
2. Search your Gmail for matching emails
3. Display emails found with LLM analysis (if configured)
4. Ask for confirmation before performing suggested actions
5. Optionally download attachments

### Search Query Examples

- `from:newsletter` - Emails from newsletters
- `subject:report` - Emails with "report" in subject
- `has:attachment` - Emails with attachments
- `is:unread` - Unread emails
- `older_than:30d` - Emails older than 30 days

### LLM Features

When LLM is configured, the script will:
- Analyze each email's content
- Categorize emails automatically
- Generate one-sentence summaries
- Suggest appropriate actions
- **Require user confirmation** before performing any actions

### Available Actions

- **archive**: Move email to archive
- **delete**: Move email to trash
- **keep**: Keep email in inbox
- **label as Important**: Suggest labeling (requires Gmail API for full implementation)
- **review**: Manual review recommended

## File Structure

```
Gmail Attachment Downloader with Python/
├── attachment.py          # Main script with LLM integration
├── llm_processor.py       # LLM processing module
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── credentials.json      # Gmail API credentials (user-provided)
└── token.json           # Gmail authentication token (auto-generated)
```

## Safety Features

- **User Confirmation**: All automated actions require explicit user approval
- **No Automatic Deletion**: Emails are never deleted without confirmation
- **Error Handling**: Comprehensive error handling and logging
- **Graceful Degradation**: Script works even when LLM is unavailable

## Troubleshooting

### LLM Not Working
- Ensure `GCP_PROJECT_ID` and `GCP_REGION` environment variables are set
- Verify Vertex AI API is enabled in your Google Cloud project
- Check authentication with `gcloud auth application-default login`

### Gmail Authentication Issues
- Delete `token.json` and run the script again to re-authenticate
- Ensure `credentials.json` is in the project root directory
- Check that the Gmail API is enabled for your Google Cloud project

### Missing Dependencies
- Run `pip install -r requirements.txt` to install all required packages
- Ensure you're using Python 3.7 or higher

## Advanced Configuration

### Custom LLM Prompts
You can modify the LLM prompt in `llm_processor.py` to change the analysis behavior:

```python
prompt = (
    f"Analyze the following email. Provide a category (e.g., 'Promotions', 'Social', 'Financial', 'Important', 'Newsletter', 'Spam', 'Personal'), "
    f"a one-sentence summary, and a suggested action (e.g., 'archive', 'delete', 'keep', 'label as Important').\n\n"
    f"Subject: {subject}\n\n"
    f"Body:\n{body_text}\n\n"
    f"Format your response as a JSON object with 'category', 'summary', and 'suggested_action' keys."
)
```

### Batch Processing
For processing multiple emails without individual confirmations, modify the confirmation logic in `attachment.py`.

## License

This project is open source and available under the MIT License.
