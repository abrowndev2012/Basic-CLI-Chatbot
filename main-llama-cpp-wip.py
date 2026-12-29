import sys
from llama_cpp import Llama

model_path = input("Please enter your AI model's .gguf file path: ").strip().strip('"')

try:
    llm = Llama(model_path=model_path, n_gpu_layers=-1, n_ctx=4096, verbose=False)
except Exception:
    print("Invalid AI model path")
    print("Quitting...")
    sys.exit()

user_instructions = (f"CUSTOM INSTRUCTIONS: {input("""Any custom instructions? 
If so enter the instructions here or leave it empty: """).strip()}")

assistant_name = "Agent".strip()

memory = [f"USER INSTRUCTIONS: {user_instructions}"]

def reply(user_input, memory):
    payload = make_payload(user_input, memory)
    try:
        response = llm.create_chat_completion(**payload)
        output = response["choices"][0]["message"]["content"]
    except Exception:
        print("The inference failed. Check your model and try again.")
        print("Quitting...")
        sys.exit()
    result = f"{assistant_name}: {output}"
    print(result)
    return result


def make_payload(query, memory):
    return {
        "messages": [
            {
                "role": "user",
                "content": "MEMORY:\n" + "\n".join(memory) + f"\n\nUser asked you: {query}"
            }
        ]
    }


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
following their custom instructions if they gave any.""", memory)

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
            agent_reply_snapshot = reply(question, memory)
            memory.append("user said: " + question)
            memory.append("AI model said: " + agent_reply_snapshot[(len(assistant_name) + 2):])