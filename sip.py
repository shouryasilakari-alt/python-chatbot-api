import requests  # Import the Requests library.

# Define the Chatbot API endpoint
url = "https://openrouter.ai/api/v1/chat/completions"

# Set headers with your free API key
headers = {
    "Authorization": "Bearer YOUR_OPENROUTER_API_KEY",
    "Content-Type": "application/json"
}

# Define the model and your message payload
data = {
    "model": "meta-llama/llama-3.3-70b-instruct:free",
    "messages": [
        {"role": "system", "content": "You are a helpful chatbot."},
        {"role": "user", "content": "Hello, who are you?"}
    ]
}

# Send a POST request and receive the server response
response = requests.post(url, headers=headers, json=data, timeout=15)

# Check the status code
if response.status_code == 200:
    # Convert the JSON response into a Python dictionary
    result = response.json()
    
    # Extract and display the bot's reply
    reply = result["choices"][0]["message"]["content"]
    print("Chatbot:", reply)
else:
    print("Error:", response.status_code, response.text)