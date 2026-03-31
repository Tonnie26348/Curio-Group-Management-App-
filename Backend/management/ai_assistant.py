import google.generativeai as genai

# --- TEMPORARY BYPASS ---
api_key = "PASTE_YOUR_REAL_KEY_HERE" 
genai.configure(api_key=api_key)

def get_task_suggestion(members, tasks):
    try:
        # 1. Ask Google what models your specific key is allowed to use
        available_models = [
            m.name for m in genai.list_models() 
            if 'generateContent' in m.supported_generation_methods
        ]
        
        if not available_models:
            return "Error: Your API key does not have access to any text models."
            
        # 2. Automatically pick the first working model on the list!
        working_model = available_models[0]
        model = genai.GenerativeModel(working_model)
        
        # 3. Send the prompt to the CuRio AI
        prompt = f"""
        You are the CuRio AI Assistant. 
        The group leader needs help assigning these tasks to these members fairly.
        
        TEAM MEMBERS: {members}
        TASKS (with complexity): {tasks}
        
        INSTRUCTIONS:
        1. Distribute the workload equally based on complexity.
        2. Format the output cleanly as a list: Task Name -> Member Name (Brief reason).
        """
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        return f"Error connecting to AI: {str(e)}"