import os, json
from dotenv import load_dotenv
from groq import Groq
from utils import tools_schema, available_tools

load_dotenv()

class SimpleAgent:
    def __init__(self, model="llama-3.1-8b-instant"):
        if not os.getenv("GROQ_API_KEY"):
            raise ValueError("GROQ_API_KEY missing in .env")
        self.client = Groq()
        self.model = model

    def run(self, prompt):
        # We use a strict system prompt to ensure the model uses the provided context
        messages = [
            {"role": "system", "content": "You are a helpful assistant. Use tools for facts. If you use a tool, you MUST use the results returned to provide your final answer. Do not ignore tool output."}, 
            {"role": "user", "content": prompt}
        ]
        
        # 1. Ask the model what to do
        resp = self.client.chat.completions.create(
            model=self.model, 
            messages=messages, 
            tools=tools_schema,
            tool_choice="auto"
        )
        msg = resp.choices[0].message
        
        # If no tool called, just return the answer
        if not msg.tool_calls:
            return msg.content

        # 2. Add the model's tool call request to history
        messages.append(msg)
        
        # 3. Execute the tools
        for tool in msg.tool_calls:
            name = tool.function.name
            args = json.loads(tool.function.arguments)
            
            # Execute the function from utils.py
            if name in available_tools:
                print(f"--- Executing Tool: {name} ---")
                result = available_tools[name](**args)
            else:
                result = f"Error: Tool {name} not found."
            
            # Append result back to messages
            messages.append({
                "role": "tool", 
                "tool_call_id": tool.id, 
                "name": name, 
                "content": result
            })

        # 4. Final call to get the answer using the tool results
        final_resp = self.client.chat.completions.create(
            model=self.model, 
            messages=messages
        )
        return final_resp.choices[0].message.content
