from azure.ai.inference import ChatCompletionsClient
from azure.identity import DefaultAzureCredential

# Authenticate with DefaultAzureCredential
credential = DefaultAzureCredential()

# Create a client for ChatCompletion
client = ChatCompletionsClient(
    endpoint="YOUR_ENDPOINT", # Replace with your Azure OpenAI or Azure AI endpoint
    credential=credential
)

# Example usage:
response = client.complete(
    messages=[{"role": "user", "content": "Say this is a test!"}]
)
print(response.choices[0].message.content)