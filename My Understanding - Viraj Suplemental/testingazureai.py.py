import os

from openai import AzureOpenAI
from azure.core.credentials import AzureKeyCredential
 


 
endpoint = "https://cibertstest.cognitiveservices.azure.com/"
model_name = "gpt-4o"
deployment = "gpt-4o"
 
subscription_key = "95369bf4-4768-4d37-940c-071117cae608"
api_version = "2024-12-01-preview"
 
client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=subscription_key,
)
 
response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant.",
        },
        {
            "role": "user",
            "content": "I am going to Paris, what should I see?",
        }
    ],
    max_tokens=4096,
    temperature=1.0,
    top_p=1.0,
    model=deployment
)
 
print(response.choices[0].message.content)