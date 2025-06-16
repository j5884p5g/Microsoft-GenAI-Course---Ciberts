from Module_Imports import *






#From Lesson 1-file1
class DestinationsPlugin:
    """A List of Random Destinations for a vacation."""

    def __init__(self):
        # List of vacation destinations
        self.destinations = [
            "Barcelona, Spain",
            "Paris, France",
            "Berlin, Germany",
            "Tokyo, Japan",
            "Sydney, Australia",
            "New York, USA",
            "Cairo, Egypt",
            "Cape Town, South Africa",
            "Rio de Janeiro, Brazil",
            "Bali, Indonesia"
        ]
        # Track last destination to avoid repeats
        self.last_destination = None

    @kernel_function(description="Provides a random vacation destination.")
    def get_random_destination(self) -> Annotated[str, "Returns a random vacation destination."]:
        # Get available destinations (excluding last one if possible)
        available_destinations = self.destinations.copy()
        if self.last_destination and len(available_destinations) > 1:
            available_destinations.remove(self.last_destination)

        # Select a random destination
        destination = random.choice(available_destinations)

        # Update the last destination
        self.last_destination = destination

        return destination
    







#####################################################
# OpenAI Client Initialization - for semantic Kernel in lesson 1 & 2
client = AsyncOpenAI(
    api_key=os.environ.get("GITHUB_TOKEN"), 
    base_url="https://models.inference.ai.azure.com/", # GitHub Models endpoint presumably
)

chat_completion_service = OpenAIChatCompletion(
    ai_model_id="gpt-4o-mini",
    async_client=client,
)

agent = ChatCompletionAgent(
    service=chat_completion_service,  # OpenAI chat completion service - provided by GitHub Models
    plugins=[DestinationsPlugin()],
    name="TravelAgent",
    instructions="You are a helpful AI Agent that can help plan vacations for customers at random destinations",
)


### ALTERNATIVE: Ollama Client Initialization - for semantic Kernel in lesson 1 & 2
chat_completion_service_ollama = OllamaChatCompletion(
    ai_model_id="mistral-nemo:latest",
    host="http://host.docker.internal:11434"
    # service_id="my-service-id", # Optional; for targeting specific services within Semantic Kernel
)

agent_ollama = ChatCompletionAgent(
    service=chat_completion_service_ollama,
    # plugins=[DestinationsPlugin()],
    name="TravelAgent",
    instructions="You are a helpful AI Agent that can help plan vacations for customers at random destinations",
)



#####################################################
#Client Initialization - for AutoGen in lesson 2

client_2 = AzureAIChatCompletionClient(
    model="gpt-4o-mini",
    endpoint="https://models.inference.ai.azure.com",
    credential=AzureKeyCredential(os.getenv("GITHUB_TOKEN")),
    model_info={
        "json_output": True,
        "function_calling": True,
        "vision": True,
        "family": "unknown",
    },
)

### ALT OLLAMA CLIENT
sk_client = OllamaChatCompletion(
    host="host.docker.internal:11434",
    ai_model_id="llama3.2:1b", 
)
ollama_settings = OllamaChatPromptExecutionSettings(
    options={"temperature": 0.5},
)

model_client = SKChatCompletionAdapter(
    sk_client, kernel=Kernel(memory=NullMemory()), prompt_settings=ollama_settings
)

agent_2 = AssistantAgent(
    name="assistant",
    model_client=model_client,
    #tools=[],
    system_message="You are a travel agent that plans great vacations",
)


#####################################################
# Azure AI Project Client Initialization - for AzureAiAgent in lesson 2

project_client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(), conn_str=os.environ["PROJECT_CONNECTION_STRING"]
)


