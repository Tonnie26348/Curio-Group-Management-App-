import json
import requests
import logging
from django.conf import settings

logger = logging.getLogger(__name__)

def suggest_task_allocation(assignment_text, members, constraints=None):
    """
    Core AI Logic: Analyzes assignment, breaks it into tasks, and 
    suggests an equitable distribution among members.
    """
    if not settings.GEMINI_API_KEY:
        return {"error": "GEMINI_API_KEY not configured"}

    member_info = "\n".join([
        f"- {m['username']} (Skills: {m.get('skills', 'General')}, Experience: {m.get('experience', 'Standard')})" 
        for m in members
    ])

    prompt = f"""
    You are an expert Project Manager AI. 
    TASK: Break down the following assignment into logical subtasks and distribute them EQUITABLY among the group members.

    ASSIGNMENT DESCRIPTION:
    {assignment_text}

    GROUP MEMBERS:
    {member_info}

    CONSTRAINTS:
    {json.dumps(constraints) if constraints else "Standard academic project constraints."}

    REQUIREMENTS:
    1. Parse the assignment into specific, actionable tasks.
    2. Estimate complexity (Low, Medium, High) and Effort (1-10).
    3. Ensure total effort is balanced across all {len(members)} members.
    4. Return ONLY a valid JSON object.

    OUTPUT FORMAT:
    {{
      "tasks": [
        {{
          "description": "Task details",
          "complexity": "High",
          "estimated_effort": 8,
          "assigned_to": "Username",
          "dependencies": []
        }}
      ],
      "summary": {{
        "total_tasks": 0,
        "distribution_fairness_score": "Scale 1-10",
        "notes": "Explanation of allocation decisions"
      }}
    }}
    """

    try:
        response = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={settings.GEMINI_API_KEY}",
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=30
        )
        response.raise_for_status()
        data = response.json()
        
        raw_text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
        # Clean markdown if AI includes it
        if "```json" in raw_text:
            raw_text = raw_text.split("```json")[1].split("```")[0].strip()
        elif "```" in raw_text:
            raw_text = raw_text.split("```")[1].split("```")[0].strip()

        return json.loads(raw_text)

    except Exception as e:
        logger.error(f"AI Allocation Error: {str(e)}")
        return {"error": str(e)}
