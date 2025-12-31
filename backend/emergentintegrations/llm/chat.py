"""
Simple LLM chat implementation using OpenAI API
This is a minimal stub for the emergentintegrations package
"""
import os
import json
import aiohttp
from typing import Optional, Dict, Any, List
import logging

logger = logging.getLogger(__name__)


class UserMessage:
    """Represents a user message"""
    def __init__(self, text: str):
        self.text = text
        self.role = "user"

    def to_dict(self):
        return {"role": self.role, "content": self.text}


class ImageContent:
    """Represents image content for multimodal messages"""
    def __init__(self, url: str = None, base64: str = None, mime_type: str = "image/jpeg"):
        self.url = url
        self.base64 = base64
        self.mime_type = mime_type

    def to_dict(self):
        if self.url:
            return {"type": "image_url", "image_url": {"url": self.url}}
        elif self.base64:
            return {
                "type": "image_url",
                "image_url": {"url": f"data:{self.mime_type};base64,{self.base64}"}
            }
        return None


class FileContentWithMimeType:
    """Represents file content with mime type"""
    def __init__(self, content: bytes, mime_type: str):
        self.content = content
        self.mime_type = mime_type

    def to_dict(self):
        import base64
        encoded = base64.b64encode(self.content).decode('utf-8')
        return {
            "type": "file",
            "file": {
                "data": encoded,
                "mime_type": self.mime_type
            }
        }


class LlmChat:
    """Simple LLM chat implementation using OpenAI API"""

    def __init__(self, api_key: str = None, session_id: str = None, system_message: str = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY") or os.getenv("BLACKBOX_API_KEY")
        self.session_id = session_id or "default"
        self.system_message = system_message or "You are a helpful assistant."
        self.provider = "openai"
        self.model = "gpt-4"
        self.max_tokens = 2048
        self.messages: List[Dict[str, str]] = []

        # Initialize with system message
        if self.system_message:
            self.messages.append({"role": "system", "content": self.system_message})

    def with_model(self, provider: str, model: str):
        """Set the model provider and name"""
        self.provider = provider.lower()
        self.model = model
        return self

    def with_max_tokens(self, max_tokens: int):
        """Set max tokens for response"""
        self.max_tokens = max_tokens
        return self

    async def send_message(self, message: UserMessage) -> str:
        """Send a message and get response"""
        try:
            # Add user message to history
            self.messages.append(message.to_dict())

            # Determine API endpoint and headers
            if self.provider == "openai" or self.provider == "gpt":
                api_url = "https://api.openai.com/v1/chat/completions"
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model": self.model if self.model.startswith("gpt") else "gpt-4",
                    "messages": self.messages,
                    "max_tokens": self.max_tokens,
                    "temperature": 0.7
                }
            elif self.provider == "blackbox":
                api_url = "https://api.blackbox.ai/v1/chat/completions"
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model": self.model,
                    "messages": self.messages,
                    "max_tokens": self.max_tokens,
                    "temperature": 0.7
                }
            else:
                # Default to OpenAI
                api_url = "https://api.openai.com/v1/chat/completions"
                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model": "gpt-4",
                    "messages": self.messages,
                    "max_tokens": self.max_tokens,
                    "temperature": 0.7
                }

            # Make API request
            async with aiohttp.ClientSession() as session:
                async with session.post(api_url, headers=headers, json=payload) as response:
                    if response.status == 200:
                        data = await response.json()
                        assistant_message = data["choices"][0]["message"]["content"]

                        # Add assistant response to history
                        self.messages.append({"role": "assistant", "content": assistant_message})

                        return assistant_message
                    else:
                        error_text = await response.text()
                        logger.error(f"API error {response.status}: {error_text}")
                        return "I apologize, but I'm having trouble processing your request. Please try again later."

        except Exception as e:
            logger.error(f"Error in send_message: {e}")
            return "I apologize, but I encountered an error. Please try again later."

    def clear_history(self):
        """Clear chat history except system message"""
        self.messages = [msg for msg in self.messages if msg.get("role") == "system"]
