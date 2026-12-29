import subprocess
import requests
import sys

subprocess.run(
    ["lms", "server", "start"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
    stdin=subprocess.DEVNULL
)

user_instructions = (f"CUSTOM INSTRUCTIONS: {input("""Any custom instructions? 
If so enter the instructions here or leave it empty: """).strip()}")

assistant_name = "Agent".strip()
assistant_model = input("Please enter your AI model's full name: ").strip()
assistant_url = input("Please input your local chat URL for LM Studio: ").strip()

memory = [f"USER INSTRUCTIONS: {user_instructions}"]

def reply(user_input, model_url, model, memory):

    payload = make_payload(user_input, model, memory)
    try:
        response = requests.post(model_url, json=payload, timeout=480)
        output = response.json()["choices"][0]["message"]["content"]
    except KeyError:
        print("Invalid AI model")
        print("Quitting...")
        sys.exit()
    except requests.exceptions.ConnectionError:
        print("LM Server connection error")
        print("Quitting...")
        sys.exit()
    except requests.exceptions.MissingSchema:
        print("Invalid URL")
        print("Quitting...")
        sys.exit()
    except requests.exceptions.RequestException:
        print("The request failed or took too long. Check your URL and try again.")
        print("Quitting...")
        sys.exit()
    result = f"{assistant_name}: {output}"
    print(result)
    return result

def make_payload(query, model, memory):
    generated_payload = {
    "model": model,
    "messages": [
        {
            "role": "user",
            "content": "MEMORY:\n" + "\n".join(memory) + f"\n\nUser asked you: {query}"
        }
    ],
    "stream": False
    }
    return generated_payload

def help_assistant():
    print("""commands:
    /help - display this message
    /quit - quits the program""")

def quit_assistant():
    confirm_quit = input("Are you sure you want to quit? (y/n): ").strip().lower()
    if confirm_quit == "y":
        sys.exit()
    elif confirm_quit == "n":
        print("Quit canceled.")
    else:
        print("Invalid response")

reply("""Greet the user in one short sentence, 
following their custom instructions if they gave any.""",
assistant_url, assistant_model, memory)

commands = {
    "/help": help_assistant,
    "/quit": quit_assistant
}

while True:
    question = input("You: ").strip()

    if question.lower() in commands:
        commands[question.lower()]()
    else:
        if question != "":
            agent_reply_snapshot = reply(question, assistant_url, assistant_model, memory)
            memory.append("user said: " + question)
            memory.append("AI model said: " + agent_reply_snapshot[(len(assistant_name) + 2):])