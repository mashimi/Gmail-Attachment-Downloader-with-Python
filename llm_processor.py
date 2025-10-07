import os
import google.generativeai as genai
import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


class LLMEmailProcessor:
    def __init__(self, api_key=None, model_name="gemini-1.5-flash"):
        self.api_key = api_key if api_key else os.getenv("GEMINI_API_KEY")
        self.model_name = model_name

        if not self.api_key:
            logging.error(
                "GEMINI_API_KEY not set. Please set the environment variable or pass it to the constructor."
            )
            raise ValueError("GEMINI_API_KEY is required for LLM integration.")

        try:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel(self.model_name)
            logging.info(f"Initialized LLM model: {self.model_name} with API key")
        except Exception as e:
            logging.error(f"Failed to initialize Gemini GenerativeModel: {e}")
            self.model = None

    def analyze_email(self, subject, body_text):
        if not self.model:
            logging.error("LLM model not initialized. Cannot analyze email.")
            return {
                "category": "Uncategorized",
                "summary": "N/A",
                "suggested_action": "review",
            }

        prompt = (
            f"Analyze the following email. Provide a category (e.g., 'Promotions', 'Social', 'Financial', 'Important', 'Newsletter', 'Spam', 'Personal'), "
            f"a one-sentence summary, and a suggested action (e.g., 'archive', 'delete', 'keep', 'label as Important').\n\n"
            f"Subject: {subject}\n\n"
            f"Body:\n{body_text}\n\n"
            f"Format your response as a JSON object with 'category', 'summary', and 'suggested_action' keys."
        )

        try:
            response = self.model.generate_content(prompt)

            # Extract the text content properly
            response_text = response.text.strip()

            # Debug: Log the raw response to see what we're getting
            logging.debug(f"Raw LLM response for '{subject}': {response_text}")

            # Try to parse as JSON first
            try:
                import json

                llm_output = json.loads(response_text)
                logging.info(f"LLM analysis for subject '{subject}': {llm_output}")
                return llm_output
            except json.JSONDecodeError:
                # If JSON parsing fails, try to extract information from text
                logging.warning(
                    f"LLM response not valid JSON for subject '{subject}'. Attempting text parsing. Raw response: {response_text}"
                )
                return self._parse_text_response(response_text, subject)

        except Exception as e:
            logging.error(f"Error during LLM analysis for subject '{subject}': {e}")
            return {
                "category": "Uncategorized",
                "summary": "Error in analysis",
                "suggested_action": "review",
            }

    def _parse_text_response(self, response_text, subject):
        """Parse LLM response when it's not valid JSON."""
        try:
            # Try to extract category, summary, and action from text
            category = "Uncategorized"
            summary = "No summary available"
            suggested_action = "review"

            # Look for patterns in the response
            lines = response_text.split("\n")

            for line in lines:
                line_lower = line.lower()
                if "category" in line_lower:
                    category = self._extract_value(line, "category")
                elif "summary" in line_lower:
                    summary = self._extract_value(line, "summary")
                elif "suggested action" in line_lower or "action" in line_lower:
                    suggested_action = self._extract_value(line, "suggested action")

            # If we couldn't extract meaningful values, use fallback logic
            if category == "Uncategorized":
                category = self._guess_category_from_subject(subject)

            result = {
                "category": category,
                "summary": summary,
                "suggested_action": suggested_action,
            }

            logging.info(f"Parsed text response for subject '{subject}': {result}")
            return result

        except Exception as e:
            logging.error(f"Error parsing text response for subject '{subject}': {e}")
            return {
                "category": "Uncategorized",
                "summary": "Parse error",
                "suggested_action": "review",
            }

    def _extract_value(self, line, key):
        """Extract value after a key in a line."""
        try:
            # Remove the key and get the value part
            value = line.split(":", 1)[1].strip()
            # Remove quotes if present
            value = value.strip("\"'")
            return value
        except:
            return "Unknown"

    def _guess_category_from_subject(self, subject):
        """Fallback category guessing based on subject keywords."""
        subject_lower = subject.lower()

        if any(
            word in subject_lower
            for word in ["offer", "sale", "discount", "promo", "deal"]
        ):
            return "Promotions"
        elif any(
            word in subject_lower
            for word in ["meeting", "reminder", "appointment", "schedule"]
        ):
            return "Work"
        elif any(
            word in subject_lower for word in ["invoice", "bill", "payment", "receipt"]
        ):
            return "Financial"
        elif any(
            word in subject_lower for word in ["dinner", "lunch", "coffee", "catch up"]
        ):
            return "Personal"
        elif any(word in subject_lower for word in ["newsletter", "update", "news"]):
            return "Newsletter"
        else:
            return "Uncategorized"


# Example Usage (for testing llm_processor.py directly)
if __name__ == "__main__":
    # Ensure you have GOOGLE_APPLICATION_CREDENTIALS set or are authenticated via gcloud CLI
    # export GCP_PROJECT_ID="your-project-id"
    # export GCP_REGION="us-central1" # Or your preferred region
    # gcloud auth application-default login

    processor = LLMEmailProcessor()

    test_subject_promo = "Exclusive Offer: Save 50% on Your Next Purchase!"
    test_body_promo = "Hi there, don't miss out on our amazing Black Friday deals. Use code BF50 at checkout."
    analysis_promo = processor.analyze_email(test_subject_promo, test_body_promo)
    print("\nPromotional Email Analysis:")
    print(analysis_promo)

    test_subject_personal = "Dinner Plans Tonight?"
    test_body_personal = (
        "Hey, are we still on for dinner at 7 PM? Let me know if you can make it."
    )
    analysis_personal = processor.analyze_email(
        test_subject_personal, test_body_personal
    )
    print("\nPersonal Email Analysis:")
    print(analysis_personal)

    test_subject_invoice = "Your monthly invoice from FooBar Inc."
    test_body_invoice = "Dear Customer, please find attached your invoice for services rendered in October. Total due: $123.45."
    analysis_invoice = processor.analyze_email(test_subject_invoice, test_body_invoice)
    print("\nInvoice Email Analysis:")
    print(analysis_invoice)
