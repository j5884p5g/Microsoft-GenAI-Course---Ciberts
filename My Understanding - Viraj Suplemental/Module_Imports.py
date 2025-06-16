# Biolerplate Python Module Imports
import os
from typing import Annotated
from dotenv import load_dotenv
import random  
import asyncio
from IPython.display import display, HTML, Image
from typing import Any
from pathlib import Path
from datetime import datetime
from pathlib import Path

# Load environment variables from .env file
load_dotenv()


#OpenAI Modules
from openai import AsyncOpenAI


# Semantic Kernel Modules
from semantic_kernel.agents import ChatCompletionAgent, ChatHistoryAgentThread
from semantic_kernel.connectors.ai.open_ai import OpenAIChatCompletion
from semantic_kernel.connectors.ai.ollama import OllamaChatCompletion                                   ### ALT Ollama for Semantic Kernel
from semantic_kernel.functions import kernel_function
from semantic_kernel.contents import FunctionCallContent, FunctionResultContent, StreamingTextContent



# AutoGen Modules
from autogen_agentchat.agents import AssistantAgent
from autogen_core.models import UserMessage
from autogen_ext.models.azure import AzureAIChatCompletionClient
from azure.core.credentials import AzureKeyCredential
from autogen_core import CancellationToken
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.ui import Console
from autogen_agentchat.agents import AssistantAgent
#Alternate Ollama Adapter for Autogen
from autogen_ext.models.semantic_kernel import SKChatCompletionAdapter
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.ollama import OllamaChatCompletion, OllamaChatPromptExecutionSettings
from semantic_kernel.memory.null_memory import NullMemory




# Azure AI Modules
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import CodeInterpreterTool  
from azure.identity import DefaultAzureCredential                   

# Azure OpenAI Modules





