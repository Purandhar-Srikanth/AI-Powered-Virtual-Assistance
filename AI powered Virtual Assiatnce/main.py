from openai import OpenAI

key = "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"

messages = []

client = OpenAI(
    api_key=key,  # This is the default and can be omitted
)

def completion(message):
    global messages
    messages.append(
        {
            "role": "user",
            "content": message
        }
    )

    chat_completion = client.chat.completions.create( messages=messages,
                        model="gpt-4o"
                        )
    
    # print(chat_completion)
    message = {
        "role": "assistant",
        "content": chat_completion.choices[0].message.content
    }
    messages.append(message)
    print(f"DEVA: {message["content"]}")

if __name__ == "__main__":
    print(f"DEVA: Hi I am DEVA, How may I help you\n")
    while True:
        user_question = input()
        print(f"User: {user_question}")
        completion(user_question)