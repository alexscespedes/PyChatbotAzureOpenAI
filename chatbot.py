from openai import AzureOpenAI
import os

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
api_key = os.environ["AZURE_OPENAI_KEY"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]


client = AzureOpenAI(
    api_key=api_key,
    api_version="2024-12-01-preview",
    azure_endpoint=endpoint
)

# print(client.api_key)

def chat_with_gpt():
    print("🤖 Azure OpenAI ChatBot (type 'exit' to quit)\n")

    messages = [{"role": "system", "content": "You are a helpful assistant."}]

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye 👋")
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model=deployment,
            messages=messages
        )

        bot_reply = response.choices[0].message.content
        print(f"Bot: {bot_reply}\n")

        messages.append({"role": "assistant", "content": bot_reply})


if __name__ == "__main__":
    chat_with_gpt()