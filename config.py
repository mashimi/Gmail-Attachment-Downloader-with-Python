"""
Configuration file for LLM-powered Gmail management system.
Users can customize LLM behavior, categories, and automation rules here.
"""

# LLM Configuration
LLM_CONFIG = {
    "model_name": "gemini-2.5-flash",
    "region": "us-central1",  # Default region for Vertex AI
    "max_retries": 3,
    "timeout": 30,  # seconds
}

# Email Categories
EMAIL_CATEGORIES = [
    "Promotions",
    "Social", 
    "Financial",
    "Important",
    "Newsletter",
    "Spam",
    "Personal",
    "Work",
    "Receipts",
    "Travel",
    "Uncategorized"
]

# Suggested Actions
SUGGESTED_ACTIONS = {
    "archive": "Move email to archive",
    "delete": "Move email to trash",
    "keep": "Keep email in inbox",
    "label": "Apply specific label",
    "review": "Manual review needed"
}

# Automation Rules (Advanced Feature)
# These rules can be applied when user confirms batch processing
AUTOMATION_RULES = {
    "auto_archive_promotions": {
        "enabled": False,  # Set to True to enable automatic archiving
        "category": "Promotions",
        "action": "archive",
        "conditions": {
            "older_than_days": 30,  # Only archive promotions older than 30 days
        }
    },
    "auto_delete_spam": {
        "enabled": False,  # Set to True to enable automatic deletion
        "category": "Spam", 
        "action": "delete",
        "conditions": {
            "older_than_days": 7,  # Only delete spam older than 7 days
        }
    },
    "keep_important": {
        "enabled": True,  # Always keep important emails
        "category": "Important",
        "action": "keep",
        "conditions": {}
    }
}

# LLM Prompt Templates
PROMPT_TEMPLATES = {
    "basic_analysis": (
        "Analyze the following email. Provide a category from this list: {categories}. "
        "Provide a one-sentence summary, and a suggested action from: {actions}. "
        "Format your response as a JSON object with 'category', 'summary', and 'suggested_action' keys.\n\n"
        "Subject: {subject}\n\n"
        "Body:\n{body}\n\n"
    ),
    "detailed_analysis": (
        "Analyze this email comprehensively. Consider:\n"
        "1. Category (choose from: {categories})\n"
        "2. Urgency level (High/Medium/Low)\n"
        "3. One-sentence summary\n"
        "4. Suggested action (choose from: {actions})\n"
        "5. Key topics mentioned\n"
        "6. Whether it requires follow-up\n\n"
        "Subject: {subject}\n\n"
        "Body:\n{body}\n\n"
        "Format your response as a JSON object with these keys: category, urgency, summary, suggested_action, topics, requires_followup"
    )
}

# User Interface Settings
UI_SETTINGS = {
    "show_preview": True,  # Show email preview before analysis
    "batch_size": 10,  # Number of emails to process before asking for confirmation
    "confirm_actions": True,  # Always ask for confirmation before performing actions
    "dry_run_mode": False,  # If True, only show what would happen without making changes
}

# Logging Configuration
LOGGING_CONFIG = {
    "level": "INFO",  # DEBUG, INFO, WARNING, ERROR
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "file": "gmail_manager.log",  # Log file name
}

def get_llm_prompt(template_name="basic_analysis", **kwargs):
    """
    Get a formatted LLM prompt based on the template name.
    """
    template = PROMPT_TEMPLATES.get(template_name, PROMPT_TEMPLATES["basic_analysis"])
    
    # Default values
    defaults = {
        "categories": ", ".join(EMAIL_CATEGORIES),
        "actions": ", ".join(SUGGESTED_ACTIONS.keys())
    }
    
    # Merge defaults with provided kwargs
    params = {**defaults, **kwargs}
    
    return template.format(**params)

def should_apply_rule(email_analysis, rule_name):
    """
    Check if an automation rule should be applied to an email based on its analysis.
    """
    rule = AUTOMATION_RULES.get(rule_name)
    if not rule or not rule["enabled"]:
        return False
    
    # Check category match
    if email_analysis.get("category") != rule["category"]:
        return False
    
    # Additional conditions can be added here based on rule["conditions"]
    # For example: check email age, sender, etc.
    
    return True
