from agent import SimpleAgent

def main():
    print("--- AI Agent (Web + Math) - Type 'exit' to quit ---")
    try:
        agent = SimpleAgent()
        while True:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ["exit", "quit", "bye"]: break
            if not user_input: continue
            
            print("Thinking...")
            print(f"AI: {agent.run(user_input)}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
