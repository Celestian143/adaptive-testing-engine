from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_study_plan(data):
    prompt = f"""
Student performance summary:
- Topics missed: {data['topics']}
- Final Ability Score (0.1 - 1.0): {data['ability']:.2f}
- Correct Answers: {data['correct_answers']}

Based on the student's performance, generate a highly structured and concise 3-step personalized study plan to improve their weak areas.
Output strictly as a 3-step numbered list. Keep each step brief and actionable.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert AI tutor generating actionable educational study plans."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=300
    )

    return response.choices[0].message.content.strip()