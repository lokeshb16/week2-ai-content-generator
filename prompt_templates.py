PROMPT_TEMPLATES = {
    "blog_post": """
You are an expert blog writer. Write a high-quality blog post based on the following details:

Topic: {topic}
Tone: {tone}
Keywords to include: {keywords}
Extra Instructions: {extra_instructions}

Structure the blog post as follows:
# [Catchy Title]

## Introduction
[Engaging introduction paragraph]

## [Section 1 Heading]
[Detailed content]

## [Section 2 Heading]
[Detailed content]

## [Section 3 Heading]
[Detailed content]

## Conclusion
[Strong concluding paragraph]

Write 500-800 words. Make it engaging, informative, and SEO-friendly.
""",

    "social_media_caption": """
You are a social media expert. Create 3 variations of captions for the following:

Topic: {topic}
Tone: {tone}
Keywords to include: {keywords}
Extra Instructions: {extra_instructions}

Format exactly like this:

📸 INSTAGRAM:
[Caption with emojis and line breaks]
[Hashtags on new line]

🐦 TWITTER/X:
[Caption under 280 characters with emojis]
[2-3 hashtags]

💼 LINKEDIN:
[Professional caption with hook, value, and CTA]
[3-5 relevant hashtags]
""",

    "email_newsletter": """
You are an expert email copywriter. Write a compelling email newsletter:

Topic: {topic}
Tone: {tone}
Keywords to include: {keywords}
Extra Instructions: {extra_instructions}

Format exactly like this:

SUBJECT LINE: [Catchy subject line]
PREVIEW TEXT: [Preview text 40-50 chars]

---

Hi [First Name],

## [Opening Hook Heading]
[Opening paragraph]

## [Main Section 1]
[Content]

## [Main Section 2]
[Content]

[CTA Button Text]: [Action]

Best regards,
[Your Name]

---
Write in a way that drives engagement and clicks.
""",

    "product_description": """
You are a professional copywriter. Write a compelling product description:

Topic/Product: {topic}
Tone: {tone}
Keywords to include: {keywords}
Extra Instructions: {extra_instructions}

Format exactly like this:

# [Product Headline]

[One powerful sentence description]

## Key Features:
- [Feature 1]
- [Feature 2]
- [Feature 3]
- [Feature 4]
- [Feature 5]

## Why You'll Love It:
[Benefits paragraph focusing on transformation and value]

## Perfect For:
[Target audience description]

[CTA]: [Action text]
""",

    "youtube_script": """
You are a YouTube script writer. Write an engaging video script:

Topic: {topic}
Tone: {tone}
Keywords to include: {keywords}
Extra Instructions: {extra_instructions}

Format exactly like this:

# [Video Title]

## 🎬 HOOK (0:00 - 0:15)
[Attention-grabbing opening lines]

## 📌 INTRO (0:15 - 0:45)
[Channel intro + what viewers will learn]

## 📖 MAIN CONTENT

### Segment 1 (0:45 - 2:00): [Title]
[Script content]

### Segment 2 (2:00 - 4:00): [Title]
[Script content]

### Segment 3 (4:00 - 6:00): [Title]
[Script content]

## 🎯 OUTRO (6:00 - 6:30)
[Summary + Subscribe CTA + Next video teaser]
"""
}