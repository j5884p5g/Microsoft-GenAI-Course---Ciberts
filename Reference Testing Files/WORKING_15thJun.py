#!/usr/bin/env python3
"""
Azure OpenAI ChatCompletion with Entra ID (Azure AD) Authentication

This script uses your Azure CLI login credentials (Entra ID) to authenticate
with Azure OpenAI, eliminating the need for API keys.
"""

##################    NOTE that you have to sign in using "az login" in the correct cli before using AzureCliCredential     ##################

import asyncio
from openai import AzureOpenAI
from azure.identity import AzureCliCredential, DefaultAzureCredential
from azure.core.credentials import AccessToken
from typing import Any

# Configuration - Your Azure OpenAI resource details
AZURE_OPENAI_ENDPOINT = "https://foundyhgof.cognitiveservices.azure.com/"  # Your endpoint
AZURE_OPENAI_API_VERSION = "2024-02-01"  # API version
DEPLOYMENT_NAME = "gpt-4o"  # Your deployment name

class TokenProvider:
    """Token provider that gets Azure AD tokens for OpenAI API calls"""
    
    def __init__(self, credential):
        self.credential = credential
        self.scope = "https://cognitiveservices.azure.com/.default"
    
    def __call__(self) -> str:
        """Get a fresh token for API calls"""
        token = self.credential.get_token(self.scope)
        return token.token

def get_azure_openai_client_with_entra_id():
    """
    Create Azure OpenAI client using Entra ID (Azure AD) authentication.
    Uses your current Azure CLI login credentials.
    """
    print("🔐 Authenticating with Entra ID using Azure CLI credentials...")
    
    # Use Azure CLI credential (your current login)
    credential = AzureCliCredential()
    
    # Create token provider
    token_provider = TokenProvider(credential)
    
    # Create the OpenAI client with Entra ID authentication
    client = AzureOpenAI(
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_version=AZURE_OPENAI_API_VERSION,
        azure_ad_token_provider=token_provider,
    )
    
    return client

# def get_azure_openai_client_with_default_credential():
#     """
#     Alternative: Create Azure OpenAI client using DefaultAzureCredential.
#     This tries multiple authentication methods in order:
#     1. Environment variables
#     2. Managed Identity (if running on Azure)
#     3. Azure CLI (your current login)
#     4. Visual Studio Code
#     5. Azure PowerShell
#     """
#     print("🔐 Authenticating with Entra ID using DefaultAzureCredential...")
    
#     credential = DefaultAzureCredential()
#     token_provider = TokenProvider(credential)
    
#     client = AzureOpenAI(
#         azure_endpoint=AZURE_OPENAI_ENDPOINT,
#         api_version=AZURE_OPENAI_API_VERSION,
#         azure_ad_token_provider=token_provider,
#     )
    
#     return client

def test_authentication(client):
    """
    Test the authentication by making a simple API call
    """
    try:
        # Try to list models to test authentication
        print("⚙️  Testing authentication...")
        
        # Make a simple chat completion call
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {"role": "user", "content": "Say 'Authentication successful!' if you can read this."}
            ],
            max_tokens=10
        )
        
        print(response.choices[0].message.content)
        return True
        
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return False

def chat_completion_example(client):
    """
    Example of using ChatCompletion with Azure OpenAI and Entra ID auth
    """
    try:
        print("🤖 Starting ChatCompletion example...")
        
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {
                    "role": "system", 
                    "content": "You are a helpful AI assistant that provides informative and concise responses."
                },
                {
                    "role": "user", 
                    "content": "Hello! Can you explain the benefits of using Entra ID authentication with Azure OpenAI instead of API keys?"
                }
            ],
            max_tokens=300,
            temperature=0.7
        )
        
        print("\n" + "="*60)
        print("💬 ChatCompletion Response:")
        print("="*60)
        print(f"Model: {response.model}")
        print(f"Content: {response.choices[0].message.content}")
        print(f"Tokens used: {response.usage.total_tokens}")
        print("="*60)
        
        return True
        
    except Exception as e:
        print(f"❌ Error calling Azure OpenAI: {e}")
        return False

# def stream_chat_completion_example(client):
#     """
#     Example of streaming ChatCompletion with Entra ID auth
#     """
#     try:
#         print("\n🌊 Starting streaming ChatCompletion example...")
        
#         stream = client.chat.completions.create(
#             model=DEPLOYMENT_NAME,
#             messages=[
#                 {
#                     "role": "system", 
#                     "content": "You are a helpful AI assistant."
#                 },
#                 {
#                     "role": "user", 
#                     "content": "Tell me a short story about AI and creativity in 2-3 sentences."
#                 }
#             ],
#             max_tokens=150,
#             temperature=0.8,
#             stream=True
#         )
        
#         print("\n📝 Streaming response:")
#         print("-" * 40)
        
#         for chunk in stream:
#             if chunk.choices[0].delta.content is not None:
#                 print(chunk.choices[0].delta.content, end="")
        
#         print("\n" + "-" * 40)
#         return True
        
#     except Exception as e:
#         print(f"❌ Error with streaming: {e}")
#         return False

def main():
    print("🚀 Azure OpenAI with Entra ID Authentication")
    print("="*50)
    #print(f"Current user: vdhara@ciberts.ai")
    #print(f"Tenant: Default Directory")
    #print(f"Subscription: Microsoft Azure Sponsorship")
    #print("="*50 + "\n")
    
    # Check if we have the required configuration
    # if AZURE_OPENAI_ENDPOINT == "https://your-resource-name.openai.azure.com/":
    #     print("⚠️  Configuration Required:")
    #     print("-" * 25)
    #     print("Please update these variables at the top of this script:")
    #     print(f"   • AZURE_OPENAI_ENDPOINT: Your Azure OpenAI resource endpoint")
    #     print(f"   • DEPLOYMENT_NAME: Your model deployment name")
    #     print("\n📋 To get these values:")
    #     print("   1. Azure Portal → Your OpenAI Resource")
    #     print("   2. Copy endpoint from 'Keys and Endpoint' section")
    #     print("   3. Go to 'Deployments' to see model deployment names")
    #     print("\n🔒 Required Permissions:")
    #     print("   • 'Cognitive Services OpenAI User' role on your OpenAI resource")
    #     return
    
    # print("🔐 Authentication Method: Entra ID (Azure AD)")
    # print("   • No API keys needed")
    # print("   • Uses your Azure CLI login")
    # print("   • Automatic token refresh")
    # print("   • Enhanced security\n")
    
    try:
        # Method 1: Azure CLI Credential (recommended)
        print("🎯 Method 1: Azure CLI Credential")
        client = get_azure_openai_client_with_entra_id()
        
        if test_authentication(client):
            print("\n📝 Running examples...\n")
            
            # Run basic chat completion
            if chat_completion_example(client):
                ...
                # # Run streaming example
                # stream_chat_completion_example(client)
        
    except Exception as e:
        print(f"\n❌ Azure CLI credential failed: {e}")
        # print("\n🔄 Trying DefaultAzureCredential...")
        
    #     try:
    #         client = get_azure_openai_client_with_default_credential()
            
    #         if test_authentication(client):
    #             chat_completion_example(client)
                
    #     except Exception as e:
    #         print(f"\n❌ DefaultAzureCredential failed: {e}")
    #         print("\n🛠️ Troubleshooting:")
    #         print("   1. Ensure you're logged in: az login")
    #         print("   2. Check your subscription: az account show")
    #         print("   3. Verify Azure OpenAI resource exists")
    #         print("   4. Confirm model deployment")
    #         print("   5. Check RBAC permissions: 'Cognitive Services OpenAI User'")

if __name__ == "__main__":
    main()

