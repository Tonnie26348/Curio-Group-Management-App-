import google.generativeai as genai
from django.conf import settings
import logging
import json

logger = logging.getLogger(__name__)

# Configure the API key from settings
genai.configure(api_key=settings.GEMINI_API_KEY)

# Use the model name confirmed by your list_models.py script
MODEL_NAME = "gemini-flash-latest"

def get_task_suggestion(members, tasks):
    """Standard AI assistant for general task suggestions."""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        prompt = f"""
        You are the CuRio AI Assistant for a university project management system.
        TEAM MEMBERS: {members}
        TASKS: {tasks}
        
        INSTRUCTIONS:
        1. Distribute workload EQUITABLY.
        2. Format output: Task Name -> Member Name (Brief reason).
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        logger.error(f"AI Assistant Error: {str(e)}")
        return f"Error: {str(e)}"

def analyze_and_allocate_tasks(assignment_text, member_list, constraints=None):
    """Advanced AI allocation with structured JSON output."""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        member_context = "\n".join([f"- {m['username']} (Skills: {m.get('skills', 'General')})" for m in member_list])
        
        prompt = f"""
        Break down this assignment and distribute tasks EQUITABLY.
        Assignment: {assignment_text}
        Members:
        {member_context}

        Return ONLY a JSON object:
        {{
          "tasks": [
            {{ "task_id": "T1", "description": "...", "complexity": "High", "estimated_effort": "5", "assigned_to": "Username", "dependencies": [] }}
          ],
          "summary": {{ "total_tasks": 1, "distribution_fairness_score": "8", "notes": "..." }}
        }}
        """
        response = model.generate_content(prompt)
        raw_text = response.text.strip()
        if "```json" in raw_text: raw_text = raw_text.split("```json")[1].split("```")[0].strip()
        elif "```" in raw_text: raw_text = raw_text.split("```")[1].split("```")[0].strip()
        return json.loads(raw_text)
    except Exception as e:
        logger.error(f"AI Allocation Error: {str(e)}")
        return {"error": str(e)}

def chat_with_ai(user_message, context_parts):
    """Handles general AI chat with project context."""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        full_prompt = "\n\n".join(context_parts) + f"\n\nUser question: {user_message}"
        response = model.generate_content(full_prompt)
        return {"reply": response.text}
    except Exception as e:
        logger.error(f"AI Chat Error: {str(e)}")
        return {"error": str(e)}
