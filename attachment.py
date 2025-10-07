import ezgmail
import os
import logging
import re
from llm_processor import LLMEmailProcessor

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def setup_llm_processor():
    """Initializes the LLM processor. Ensure GEMINI_API_KEY is set as environment variable."""
    try:
        # Use the Gemini API key directly
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            logging.warning("GEMINI_API_KEY not set. LLM features may not work without proper configuration.")
            return None
        return LLMEmailProcessor(api_key=api_key)
    except Exception as e:
        logging.error(f"Could not initialize LLMProcessor: {e}")
        return None

def attachmentdownload(resulthreads):
    """
    Downloads attachments from Gmail threads.
    This function remains largely the same for attachment handling.
    """
    countofresults = len(resulthreads)
    downloaded_count = 0
    try:
        for i in range(countofresults):
            if resulthreads[i].hasAttachments: # ezgmail has a direct check for attachments
                if len(resulthreads[i].messages) > 1:
                    for j in range(len(resulthreads[i].messages)):
                        # Only download if the specific message has attachments
                        if resulthreads[i].messages[j].hasAttachments:
                            resulthreads[i].messages[j].downloadAllAttachments()
                            downloaded_count += len(resulthreads[i].messages[j].attachments) # Count actual attachments
                else:
                    if resulthreads[i].messages[0].hasAttachments:
                        resulthreads[i].messages[0].downloadAllAttachments()
                        downloaded_count += len(resulthreads[i].messages[0].attachments)
            else:
                logging.info(f"Thread '{resulthreads[i].messages[0].subject}' has no attachments to download.")
        logging.info(f"Download complete. Total attachments downloaded: {downloaded_count}. Please check your root directory.")
    except Exception as e:
        logging.error(f"Error occurred while downloading attachment(s): {e}")
        raise

def process_email_with_llm(email_message, llm_processor):
    """
    Sends an email's content to the LLM for analysis and suggests an action.
    """
    if not llm_processor:
        logging.warning("LLM processor not initialized. Skipping LLM analysis.")
        return {"category": "N/A", "summary": "LLM not available", "suggested_action": "review"}

    subject = email_message.subject
    body_text = email_message.plainText # Use plainText for LLM analysis

    if not body_text:
        # Try HTML if plainText is empty, though plainText is usually better for LLMs
        body_text = email_message.htmlText
        # You might want to strip HTML tags if using htmlText
        if body_text:
            logging.warning(f"Using HTML content for LLM analysis of '{subject}' as plainText is empty.")
            # Simple HTML stripping (consider a proper library like BeautifulSoup for robust stripping)
            body_text = re.sub(r'<.*?>', '', body_text)
            body_text = body_text.replace('&nbsp;', ' ').strip()

    if not body_text:
        logging.warning(f"Email '{subject}' has no detectable body text for LLM analysis.")
        return {"category": "N/A", "summary": "No body text", "suggested_action": "review"}

    logging.info(f"Analyzing email: '{subject}' with LLM...")
    analysis = llm_processor.analyze_email(subject, body_text)
    return analysis

def perform_suggested_action(email_message, suggested_action):
    """
    Performs an action on the email message based on LLM's suggestion.
    This is a conceptual function; implement with care!
    """
    subject = email_message.subject
    try:
        if suggested_action == "archive":
            email_message.archive()
            logging.info(f"Archived email: '{subject}'")
        elif suggested_action == "delete":
            email_message.trash() # Moves to trash
            logging.info(f"Moved to trash: '{subject}'")
        elif suggested_action == "label as Important":
            # ezgmail doesn't have a direct 'add label' method.
            # You'd need to use the lower-level Gmail API client here.
            # For simplicity, we'll just log it for now.
            logging.info(f"Would label email: '{subject}' as 'Important'")
        elif suggested_action == "keep" or suggested_action == "review":
            logging.info(f"Kept email: '{subject}' for {suggested_action} (no action taken).")
        else:
            logging.warning(f"Unknown suggested action '{suggested_action}' for email: '{subject}'. No action taken.")
    except Exception as e:
        logging.error(f"Failed to perform action '{suggested_action}' on email '{subject}': {e}")


if __name__ == '__main__':
    # Initialize LLM processor once
    llm_processor = setup_llm_processor()

    query = input("Enter search query (e.g., 'from:newsletter' or 'subject:report'): ")
    # Ensure all searches consider attachments for backward compatibility
    # But also fetch all emails for LLM processing
    newquery = query # We want all emails, then LLM can filter
    logging.info(f"Searching Gmail with query: '{newquery}'")

    resulthreads = ezgmail.search(newquery, includeSpamTrash=False) # Exclude spam/trash from initial search

    if len(resulthreads) == 0:
        logging.info("No emails found matching your query.")
    else:
        logging.info(f"Found {len(resulthreads)} email threads.")
        print("\n--- Emails Found ---")
        for i, thread in enumerate(resulthreads):
            # For simplicity, let's process the first message in each thread
            # You might want to process all messages in a thread depending on your logic
            message = thread.messages[0]
            print(f"[{i+1}] Subject: {message.subject} | From: {message.sender}")

            if llm_processor:
                llm_analysis = process_email_with_llm(message, llm_processor)
                print(f"    LLM Category: {llm_analysis['category']}")
                print(f"    LLM Summary: {llm_analysis['summary']}")
                print(f"    LLM Suggested Action: {llm_analysis['suggested_action']}")
                # Optional: Ask user for confirmation before acting
                # This is crucial for automation to prevent accidental deletion
                confirm_action = input(f"    Confirm action '{llm_analysis['suggested_action']}' for this email (Yes/No/Skip thread)? ").lower()
                if confirm_action == "yes":
                    perform_suggested_action(message, llm_analysis['suggested_action'])
                elif confirm_action == "skip thread":
                    continue # Move to next thread
                else:
                    logging.info("Action not confirmed by user.")
            else:
                print("    LLM not available for analysis.")

        print("\n--- Attachment Download ---")
        # Prompt for attachment download remains as original functionality
        if any(thread.hasAttachments for thread in resulthreads): # Check if any thread has attachments
            try:
                ask_download = input("Do you want to download attachments from any of the results (Yes/No)? ").lower()
                if ask_download == "yes":
                    # Filter only threads with attachments for downloading
                    threads_with_attachments = [t for t in resulthreads if t.hasAttachments]
                    if threads_with_attachments:
                        attachmentdownload(threads_with_attachments)
                    else:
                        print("No attachments found in the filtered results to download.")
                else:
                    print("Attachment download skipped.")
            except Exception as e:
                logging.error(f"Error during attachment download prompt: {e}")
        else:
            print("No attachments found in any of the search results.")

    logging.info("Program finished.")
