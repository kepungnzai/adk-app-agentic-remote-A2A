import logging
import os
from typing import Any
from google.adk.a2a.utils.agent_to_a2a import to_a2a
import vertexai
from dotenv import load_dotenv
from google.adk.artifacts import GcsArtifactService, InMemoryArtifactService
from google.cloud import logging as google_cloud_logging
from vertexai.agent_engines.templates.adk import AdkApp

from agent_skills_tutorial.agent import root_agent as adk_app
from agent_skills_tutorial.app_utils.telemetry import setup_telemetry
from agent_skills_tutorial.app_utils.typing import Feedback
from a2a.types import AgentCard

# Load environment variables from .env file at runtime
load_dotenv()

my_agent_card = AgentCard(
    name="file_agent",
    url="http://localhost:8001",
    description="Test agent from file",
    version="1.0.0",
    capabilities={},
    skills=[],
    defaultInputModes=["text/plain"],
    defaultOutputModes=["text/plain"],
    supportsAuthenticatedExtendedCard=False,
)

# convert ADK agent to A2A agent
a2a_app = to_a2a(adk_app, port=8001, agent_card=my_agent_card)
