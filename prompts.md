# Prompts Used in the AI Tweet Generator

## 1. Brand Voice Analysis Prompt
This prompt is designed to extract the core personality and communication style of any brand provided by the user.

```text
Analyze the brand voice of {brand_name}.
Industry: {industry}
Product Description: {product_desc}

Give me exactly 4 bullet points:
1. Brand tone
2. Target audience
3. Content themes
4. Communication style
```

## 2. Tweet Generation Prompt
This prompt uses the outputs of the previous analysis to construct 10 highly tailored tweets that match the exact tone and objective.

```text
Generate exactly 10 tweets for {brand_name}.

Brand voice and context to follow:
{brand_voice}

Campaign Objective: {campaign_objective}

The tweets should be:
- engaging
- promotional
- witty
- motivational
- informative

Format the output clearly with numbers (1️⃣, 2️⃣, etc.) and include relevant emojis and hashtags.
```
