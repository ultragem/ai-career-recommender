import anthropic
import os

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def explain_recommendations(user_data: dict, recommendations: list) -> list:
    explained = []

    for career in recommendations:
        prompt = f"""
You are a career counsellor. Based on the user profile below, explain in 2-3 sentences 
why "{career['title']}" is a good career match for them. Be specific, encouraging, and personalised.

User Profile:
- Interests: {user_data.get('interests', 'Not specified')}
- Skills: {user_data.get('skills', 'Not specified')}
- Education Background: {user_data.get('education', 'Not specified')}
- Career Goals: {user_data.get('goals', 'Not specified')}

Career: {career['title']}
Match Score: {career['match_score']}%
Career Description: {career['description']}

Respond with only the explanation paragraph, nothing else.
        """

        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=200,
            messages=[{"role": "user", "content": prompt}]
        )

        career['explanation'] = message.content[0].text
        explained.append(career)

    return explained