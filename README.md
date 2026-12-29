# basic command-line chatbot

a chatbot that runs in your terminal and talks to an ai model on your own computer, using ollama, lm studio or llama.cpp. it remembers what you say during the chat, and you can give it custom instructions.

i built this 3 days into learning python.

## features

- works with ollama, lm studio or llama.cpp
- basic memory
- custom instructions
- commands, e.g. `/help` and `/quit`
- basic model picking

## what you need

- [python](https://www.python.org/) 3.12 or newer
- [uv](https://docs.astral.sh/uv/), which installs the python packages
- one of these:
  - [ollama](https://ollama.com/), with a model downloaded
  - [lm studio](https://lmstudio.ai/), including its `lms` command-line tool, with a model downloaded
  - a `.gguf` model file for the llama.cpp version, which doesn't need a separate app. uv installs [llama-cpp-python](https://github.com/abetlen/llama-cpp-python) for you, but it may need a c++ compiler to build (on mac, run `xcode-select --install`)

## how to run

1. open a terminal in the project folder.

2. start the version you want.

   ollama:

   ```bash
   uv run --with requests main-ollama-wip.py
   ```

   lm studio:

   ```bash
   uv run --with requests main-lm-studio-wip.py
   ```

   llama.cpp:

   ```bash
   uv run --with llama-cpp-python main-llama-cpp-wip.py
   ```

3. answer the questions.

   ollama and lm studio:
   - **custom instructions:** how you want the ai to act, or press enter to skip
   - **model name:** the full name, as shown by `ollama list` or `lms ls`
   - **chat url:** the default for your app:

   | app | chat url |
   | --- | --- |
   | ollama | `http://localhost:11434/api/chat` |
   | lm studio | `http://localhost:1234/v1/chat/completions` |

   llama.cpp:
   - **model file path:** the full path to your `.gguf` file
   - **custom instructions:** same as above

4. start chatting! type `/help` to see the commands or `/quit` to exit.

## example

```text
You: hi my name is jake.
Agent: Hi Jake! It's great to meet you. Is there anything I can help you with today?
You: what is my name
Agent: You are known as Jake! Is there anything else I can help you with?
```

## known limitations

- all three versions are still a work in progress.
- long chats get slower, because the whole chat is sent every time.
- the llama.cpp version has a 4096-token limit, so it closes with an error once the chat gets too long.
- it forgets the chat when you close it.
- if a request goes wrong, the program closes.

## what i learned

- using `try` and `except` to show clear messages instead of crashing
- storing the chat in a list, and using `join()` to turn it into text for the ai
- using a dictionary to match commands like `/help` to functions
- using a `while` loop to keep the chat going
- cleaning up user input with `strip()`
- sending requests to ollama and lm studio with `requests`
- starting ollama and lm studio from python with `subprocess`
- reading replies from two apis that use different json formats
- running a model directly in python with `llama-cpp-python`, without a server
