from google import genai
import os
from dotenv import load_dotenv
from prompt_templates import PROMPT_TEMPLATES

load_dotenv()

class ContentGenerator:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env file")
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"

    def generate(self, content_type, topic, tone, keywords="", extra_instructions=""):
        try:
            if content_type not in PROMPT_TEMPLATES:
                return {"success": False, "error": "Invalid content type"}

            prompt = PROMPT_TEMPLATES[content_type].format(
                topic=topic,
                tone=tone,
                keywords=keywords if keywords else "No specific keywords",
                extra_instructions=extra_instructions if extra_instructions else "None"
            )

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )
            content = response.text

            return {
                "success": True,
                "content": content,
                "word_count": len(content.split()),
                "char_count": len(content),
                "content_type": content_type,
                "tone": tone,
                "topic": topic
            }

        except Exception as e:
            return {"success": False, "error": str(e)}

    def refine(self, original_content, refinement_instruction):
        try:
            prompt = f"""Here is existing content:

{original_content}

Please refine it based on this instruction: {refinement_instruction}

Return only the refined content, no extra explanation."""

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )
            content = response.text

            return {
                "success": True,
                "content": content,
                "word_count": len(content.split()),
                "char_count": len(content)
            }

        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_content_types(self):
        return [
            {"id": "blog_post", "label": "Blog Post", "description": "Full blog article with sections", "emoji": "📝"},
            {"id": "social_media_caption", "label": "Social Media", "description": "Instagram, Twitter & LinkedIn captions", "emoji": "📱"},
            {"id": "email_newsletter", "label": "Email Newsletter", "description": "Professional email with CTA", "emoji": "📧"},
            {"id": "product_description", "label": "Product Description", "description": "Compelling product copy", "emoji": "🛍️"},
            {"id": "youtube_script", "label": "YouTube Script", "description": "Full video script with timestamps", "emoji": "🎬"}
        ]

    def get_tones(self):
        return [
            "Professional",
            "Casual",
            "Humorous",
            "Inspirational",
            "Persuasive",
            "Educational"
        ]