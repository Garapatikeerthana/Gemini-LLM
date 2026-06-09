

from google import genai

# Connect to Google using your API key
client = genai.Client(api_key="your API key here")

print("Gemini is ready! Type 'exit' to stop chatting.\n")

# This loop keeps the chat going forever until you type 'exit'
while True:
    # 1. Get input from you in the terminal
    user_message = input("You: ")
    
    # If you type 'exit', break out of the loop and stop the program
    if user_message.lower() == 'exit':
        print("Gemini: Goodbye!")
        break
        
    # 2. Send your message to Gemini
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=user_message,
    )
    
    # 3. Print Gemini's answer
    print(f"Gemini: {response.text}\n")