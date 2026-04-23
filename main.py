"""
Gemini AI Chatbot
A simple interactive terminal chatbot powered by Google's Gemini 2.0 Flash model.
"""

import getpass
from google import genai  # pip install google-genai


def get_api_key() -> str:
    """Prompt the user for their Gemini API key securely."""
    print("Enter your Gemini API key (input is hidden for security).")
    print("Get one free at: https://aistudio.google.com/app/apikey\n")
    return getpass.getpass("Paste your Gemini API key: ")


def run_chat(client: genai.Client, model: str = "gemini-2.0-flash") -> None:
    """Run the main interactive chat loop."""
    print("\n" + "=" * 40)
    print("  Gemini AI Chat — type 'exit' to quit")
    print("=" * 40 + "\n")

    while True:
        try:
            user_msg = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not user_msg:
            continue

        if user_msg.lower() in {"exit", "quit", "q"}:
            print("Goodbye!")
            break

        response = client.models.generate_content(
            model=model,
            contents=user_msg,
        )
        print(f"\nAI: {response.text}\n")
        print("-" * 20)


def main() -> None:
    print("--- Gemini AI Chatbot ---\n")

    api_key = get_api_key()

    try:
        client = genai.Client(api_key=api_key)
        run_chat(client)
    except Exception as e:
        print(f"\n[Error] Could not connect. Check your API key.\nDetails: {e}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
