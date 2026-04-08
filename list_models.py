from google import genai

# Create client with your API key
client = genai.Client(api_key="XXXXXXXXX")  # Replace with your actual key

# List available models
models = client.models.list()
print("Available models:")
for m in models:
    print("-", m.name)
