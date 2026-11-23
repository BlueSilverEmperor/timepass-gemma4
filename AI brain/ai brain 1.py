import ollama

def gemma_chat():
    # Initialize message history with a system prompt
    messages = [
        {
            'role': 'system', 
            'content': 'You are a helpful and concise AI assistant running Gemma 4:e4b.'
        }
    ]

    print("--- Gemma 4:e4b Chatbot (Type 'exit' to quit) ---")

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['exit', 'quit']:
            break

        # Add user message to history
        messages.append({'role': 'user', 'content': user_input})

        print("Gemma: ", end='', flush=True)

        # Generate response with streaming enabled
        # Gemma 4:e4b works best with temperature=1.0 and top_p=0.95
        stream = ollama.chat(
            model='gemma4:e4b',
            messages=messages,
            stream=True,
            options={
                'temperature': 1.0,
                'top_p': 0.95,
                'top_k': 64
            }
        )

        full_response = ""
        for chunk in stream:
            content = chunk['message']['content']
            print(content, end='', flush=True)
            full_response += content

        # Save the model's response to history for context in next turns
        messages.append({'role': 'assistant', 'content': full_response})
        print()

if __name__ == "__main__":
    gemma_chat()