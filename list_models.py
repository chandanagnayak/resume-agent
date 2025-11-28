from google import genai

# Create client with your API key
client = genai.Client(api_key="AIzaSyBOMGjftG3g1LSPXfTp1Jwbq8iwhD_u0Ss")  # Replace with your actual key

# List available models
models = client.models.list()
print("Available models:")
for m in models:
    print("-", m.name)
