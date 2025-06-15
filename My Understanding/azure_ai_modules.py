from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import CodeInterpreterTool  
from azure.identity import DefaultAzureCredential           

import os
from dotenv import load_dotenv

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import CodeInterpreterTool
from azure.identity import DefaultAzureCredential
from typing import Any
from pathlib import Path
from datetime import datetime


from IPython.display import display, HTML, Image
from pathlib import Path
from typing import Any