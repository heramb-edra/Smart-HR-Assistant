from agents.orchestrator import OrchestratorAgent

def main():
    orchestrator = OrchestratorAgent()

    print("HR Assistant ChatBot")
    print("Ask about policies, request leave, or give feedback")
    print("Type 'quit' to exit\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break

        if not user_input:
            continue
        response = orchestrator.chat(user_input)
        print(f"Assistant: {response}\n")

if __name__ == "__main__":
    main()