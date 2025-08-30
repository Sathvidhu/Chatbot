from transformers import pipeline

# Load GPT-2 small model
chatbot = pipeline(
    "text-generation",
    model="distilgpt2",
    truncation=True   # 👈 explicitly tell it to truncate
)

def chat_with_bot(user_input):
    response = chatbot(
    user_input,
    max_new_tokens=150,   # longer replies
    do_sample=True,       # randomness on
    temperature=0.8,      # creativity (0.7–1.0)
    top_p=0.9,            # nucleus sampling
    pad_token_id=50256    # explicitly set pad token
)[0]['generated_text']

    return response

if __name__ == "__main__":
    print("Local Chatbot ready! Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Bot: Goodbye 👋")
            break

        response = chat_with_bot(user_input)
        print("Bot:", response)
