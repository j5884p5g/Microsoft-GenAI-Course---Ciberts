from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential

# class TokenProvider:
#     """Token provider that gets Azure AD tokens for OpenAI API calls"""
    
#     def __init__(self, credential):
#         self.credential = credential
#         self.scope = "https://cognitiveservices.azure.com/.default"
    
#     def __call__(self) -> str:
#         """Get a fresh token for API calls"""
#         token = self.credential.get_token(self.scope)
#         return token.token
    
credential = AzureCliCredential()  # Use DefaultAzureCredential for authentication

# token_provider = TokenProvider(credential)

project = AIProjectClient(
  endpoint="https://ciberts-9023-resource.cognitiveservices.azure.com/",  # Replace with your endpoint
  credential=credential,  # Use AzureCliCredential or DefaultAzureCredential)
)

agent = project.agents.create_agent(
            name="ciberagents",
            instructions="You are helpful agent",
            model="gpt-4o",  # Replace with your model
        )



def test_authentication(client):
    """
    Test the authentication by making a simple API call.
    """
    try:
        # Example API call to list projects
        projects = client.list_projects()
        print("Authentication successful! Projects:")
        for project in projects:
            print(f"- {project.name}")
    except Exception as e:
        print(f"Authentication failed: {e}")




def create_project_example(client):
    """
    Example of creating a project using Azure AI Projects.
    """
    try:
        print("Creating a new project...")
        project_name = "MyTestProject"
        project_description = "This is a test project created for demonstration purposes."
        
        new_project = client.create_project(
            name=project_name,
            description=project_description
        )
        
        print(f"Project created successfully: {new_project.name}")
    except Exception as e:
        print(f"Failed to create project: {e}")


def main():
    """
    Main function to run the tests and examples.
    """
    # print("Starting Azure AI Projects authentication test...")
    
    # # Test authentication
    # test_authentication(project)
    
    # # Create a project example
    # create_project_example(project)

if __name__ == "__main__":
    main()
