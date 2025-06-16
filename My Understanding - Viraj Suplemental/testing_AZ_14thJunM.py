#!/usr/bin/env python3
"""
Azure OpenAI ChatCompletion with Entra ID (Azure AD) Authentication

This script uses your Azure CLI login credentials (Entra ID) to authenticate
with Azure OpenAI, eliminating the need for API keys.
"""
from azure_ai_modules import *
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


def get_azure_ai_client_with_entra_id():
    """
    Create Azure AI client using Entra ID (Azure AD) authentication.
    Uses your current Azure CLI login credentials.
    """
    print("🔐 Authenticating with Entra ID using Azure CLI credentials...")
    
    # Use Azure CLI credential (your current login)
    credential = AzureCliCredential()
    
    # Create token provider
    token_provider = TokenProvider(credential)
    
    # Create the AI Project client with Entra ID authentication
    client = AIProjectClient(
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_version=AZURE_OPENAI_API_VERSION,
        azure_ad_token_provider=token_provider,
        endpoint="https://foundyhgof.services.ai.azure.com/api/projects/project",
        subscription_id="a3b95a93-449e-403c-8cf7-c4eb79177771",
        resource_group_name="foundyhgof",
        project_name="ciberagents",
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

###############################################################################################################
###############################################################################################################
###############################################################################################################
###############################################################################################################


async def run_agent_with_visualization():

    project_client = get_azure_ai_client_with_entra_id()

    html_output = "<h2>Azure AI Agent Execution</h2>"

    with project_client:
        # Create an instance of the CodeInterpreterTool
        code_interpreter = CodeInterpreterTool()

        # The CodeInterpreterTool needs to be included in creation of the agent
        # Ensure to set the correct model name as deployed in Azure AI Foundry for your use case
        agent = project_client.agents.create_agent(
            model="gpt-4o-mini",
            name="my-agent",
            instructions="You are helpful agent",
            tools=code_interpreter.definitions,
            tool_resources=code_interpreter.resources,
        )
        html_output += f"<div><strong>Created agent</strong> with ID: {agent.id}</div>"

        # Create a thread
        thread = project_client.agents.create_thread()
        html_output += f"<div><strong>Created thread</strong> with ID: {thread.id}</div>"

        # User query - display nicely
        user_query = "Could you please create a bar chart for the operating profit using the following data and provide the file to me? Bali: 100 Travelers, Paris: 356 Travelers, London: 900 Travelers, Tokyo: 850 Travellers"
        html_output += "<div style='margin:15px 0; padding:10px; background-color:#f5f5f5; border-left:4px solid #007bff; border-radius:4px;'>"
        html_output += "<strong>User:</strong><br>"
        html_output += f"<div style='margin-left:15px'>{user_query}</div>"
        html_output += "</div>"

        # Create a message
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_query,
        )

        # Run the agent - show a "processing" message
        display(HTML(
            html_output + "<div style='color:#007bff'><i>Processing request...</i></div>"))

        # Execute the run
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id)

        # Update status
        status_color = 'green' if run.status == 'completed' else 'red'
        html_output += f"<div><strong>Run finished</strong> with status: <span style='color:{status_color}'>{run.status}</span></div>"

        if run.status == "failed":
            html_output += f"<div style='color:red'><strong>Run failed:</strong> {run.last_error}</div>"

        # Get messages from the thread
        messages = project_client.agents.list_messages(thread_id=thread.id)

        # Format assistant response
        html_output += "<div style='margin:15px 0; padding:10px; background-color:#f0f7ff; border-left:4px solid #28a745; border-radius:4px;'>"
        html_output += "<strong>Assistant:</strong><br>"

        # Handle messages based on the actual structure
        # First, try to get the assistant's text responses
        try:
            # First approach - if messages is a list of objects with role attribute
            assistant_msgs = [msg for msg in messages if hasattr(
                msg, 'role') and msg.role == "assistant"]

            if assistant_msgs:
                last_msg = assistant_msgs[-1]
                if hasattr(last_msg, 'content'):
                    if isinstance(last_msg.content, list):
                        for content_item in last_msg.content:
                            if hasattr(content_item, 'type') and content_item.type == "text":
                                html_output += f"<div style='margin-left:15px; white-space:pre-wrap'>{content_item.text.value}</div>"
                    elif isinstance(last_msg.content, str):
                        html_output += f"<div style='margin-left:15px; white-space:pre-wrap'>{last_msg.content}</div>"

            # If no messages were found with the above approach, try a different structure
            if not assistant_msgs:
                # If messages is a class with attributes
                if hasattr(messages, 'data'):
                    for msg in messages.data:
                        if hasattr(msg, 'role') and msg.role == "assistant":
                            if hasattr(msg, 'content'):
                                html_output += f"<div style='margin-left:15px; white-space:pre-wrap'>{msg.content}</div>"

        except Exception as e:
            html_output += f"<div style='color:red'><strong>Error processing messages:</strong> {str(e)}</div>"

        html_output += "</div>"

        # Handle image contents based on the actual structure
        saved_images = []
        try:
            # Try to access image_contents as an attribute
            if hasattr(messages, 'image_contents'):
                for image_content in messages.image_contents:
                    file_id = image_content.image_file.file_id
                    file_name = f"{file_id}_image_file.png"
                    project_client.agents.save_file(
                        file_id=file_id, file_name=file_name)
                    saved_images.append(file_name)
                    html_output += f"<div style='margin-top:10px'><strong>Generated Image:</strong> {file_name}</div>"
        except Exception as e:
            html_output += f"<div style='color:orange'><i>Note: No images found or error processing images</i></div>"

        # Handle file path annotations based on the actual structure
        try:
            # Try to access file_path_annotations as an attribute
            if hasattr(messages, 'file_path_annotations'):
                for file_path_annotation in messages.file_path_annotations:
                    file_name = Path(file_path_annotation.text).name
                    project_client.agents.save_file(
                        file_id=file_path_annotation.file_path.file_id, file_name=file_name)
                    html_output += "<div style='margin:10px 0; padding:8px; background-color:#f8f9fa; border:1px solid #ddd; border-radius:4px;'>"
                    html_output += f"<strong>Generated File:</strong> {file_name}<br>"
                    html_output += f"<strong>Type:</strong> {file_path_annotation.type}<br>"
                    html_output += "</div>"
        except Exception as e:
            html_output += f"<div style='color:orange'><i>Note: No file annotations found or error processing files</i></div>"

        # Delete the agent once done
        project_client.agents.delete_agent(agent.id)
        html_output += "<div style='margin-top:10px'><i>Agent deleted after completion</i></div>"

        # Final display of all content
        display(HTML(html_output))

        # Display any saved images
        for img_file in saved_images:
            display(Image(img_file))

# Execute the function
asyncio.run(run_agent_with_visualization())


print("\nAzureAI Usage Over----\n\n")  # For better readability in output



###############################################################################################################
###############################################################################################################
###############################################################################################################
###############################################################################################################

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

