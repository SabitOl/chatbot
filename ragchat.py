import os
import sys
import readline
import openai
from openai import OpenAI
import tiny_rag


MAX_MESSAGE = 20
SYSTEM_PROMPT = {"role": "system", "content": f"Only use the policies in {tiny_rag.POLICIES} to answer questions. Say I will refer you to support rep for questions not in the policies!"}
MODEL = "qwen/qwen3.8-27b"
history = [SYSTEM_PROMPT]
api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    sys.exit("GROQ_API_KEY is not set. Create a key in the Groq console and export it first.")
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key,
)

def ask(text):
    global history
    if len(history) > MAX_MESSAGE:
        history = [SYSTEM_PROMPT]
        print("History reached 20 messages and was cleared.")
    history.append({"role": "user", "content": text})
    try:
        response = client.chat.completions.create(
            model=MODEL,
            max_tokens=1024,
            messages=history,
        )
    except openai.AuthenticationError:
        history.pop()
        return "Your API key is missing or wrong. Check GROQ_API_KEY."
    except Exception as error:
        history.pop()
        return f"Error in API response: {error}"
    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    return reply

def main():
    global history
    print("Welcome! Type 'quit' to stop the chat or 'clear' to clear the history.")
    while True:
        try:
            text = input("You> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChat ended. See you soon.")
            break
        if not text:
            continue
        if text.lower() == "quit":
            print("Hope to see you back soon!")
            break
        if text.lower() == "clear":
            history = [SYSTEM_PROMPT]
            print("History cleared.")
            continue
        print("Bot>", ask(text))

if __name__ == "__main__":
    main()