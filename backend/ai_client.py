"""
AI Client for generating summaries and embeddings.

This module provides a wrapper for calling external AI APIs (OpenAI, Anthropic, etc.)
to generate summaries and embeddings for content.

Currently stubbed with mock responses. See comments below for integration instructions.
"""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class AIClient:
    """
    AI Client wrapper for text generation and embeddings.

    Supports multiple AI providers:
    - OpenAI (GPT-4, GPT-3.5-turbo)
    - Anthropic (Claude)
    - Hugging Face
    - Local models
    """

    def __init__(self, provider: str = "openai"):
        """
        Initialize the AI client.

        Args:
            provider: The AI provider to use ("openai", "anthropic", "huggingface")
        """
        self.provider = provider
        self.api_key = self._get_api_key()

        # TODO: Initialize the actual API client here
        # Example for OpenAI:
        # from openai import OpenAI
        # self.client = OpenAI(api_key=self.api_key)

        # Example for Anthropic:
        # from anthropic import Anthropic
        # self.client = Anthropic(api_key=self.api_key)

    def _get_api_key(self) -> Optional[str]:
        """
        Get API key from environment variables based on provider.

        Returns:
            API key if found, None otherwise
        """
        # Map provider names to environment variable names
        key_mapping = {
            "openai": "OPENAI_API_KEY",
            "anthropic": "ANTHROPIC_API_KEY",
            "huggingface": "HUGGINGFACE_API_KEY"
        }

        env_var = key_mapping.get(self.provider)
        if env_var:
            return os.getenv(env_var)
        return None

    def generate_summary(self, content: str, max_length: int = 100) -> str:
        """
        Generate a short summary of the given content using AI.

        Args:
            content: The text content to summarize
            max_length: Maximum length of the summary in characters

        Returns:
            A concise 1-sentence summary of the content
        """

        # STUB: Return a mock summary for now
        # This is a placeholder until real API integration is added

        # TODO: Replace this with actual API call
        # When ready to integrate, uncomment the appropriate section below:

        # ==================== OPENAI INTEGRATION ====================
        # OpenAI API is now ACTIVE
        # Using GPT-3.5-turbo for fast, cost-effective summaries

        if self.provider == "openai" and self.api_key:
            try:
                from openai import OpenAI
                client = OpenAI(api_key=self.api_key)

                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",  # or "gpt-4" for better results
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful assistant that creates concise one-sentence summaries."
                        },
                        {
                            "role": "user",
                            "content": f"Summarize this in one sentence (max {max_length} chars):\n\n{content}"
                        }
                    ],
                    max_tokens=50,
                    temperature=0.5
                )

                summary = response.choices[0].message.content.strip()
                return summary[:max_length]

            except Exception as e:
                print(f"OpenAI API error: {e}")
                # Fallback to word-based summary
                return self._fallback_summary(content)

        # ==================== ANTHROPIC (CLAUDE) INTEGRATION ====================
        # To use Anthropic Claude API:
        # 1. Install: pip install anthropic
        # 2. Set ANTHROPIC_API_KEY in .env file
        # 3. Uncomment and use this code:

        """
        if self.provider == "anthropic" and self.api_key:
            try:
                from anthropic import Anthropic
                client = Anthropic(api_key=self.api_key)

                message = client.messages.create(
                    model="claude-3-haiku-20240307",  # Fast and cost-effective
                    max_tokens=100,
                    messages=[
                        {
                            "role": "user",
                            "content": f"Summarize this in one sentence (max {max_length} chars):\n\n{content}"
                        }
                    ]
                )

                summary = message.content[0].text.strip()
                return summary[:max_length]

            except Exception as e:
                print(f"Anthropic API error: {e}")
                # Fallback to word-based summary
                return self._fallback_summary(content)
        """

        # ==================== HUGGING FACE INTEGRATION ====================
        # To use Hugging Face API:
        # 1. Install: pip install requests
        # 2. Set HUGGINGFACE_API_KEY in .env file
        # 3. Uncomment and use this code:

        """
        if self.provider == "huggingface" and self.api_key:
            try:
                import requests

                API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
                headers = {"Authorization": f"Bearer {self.api_key}"}

                payload = {
                    "inputs": content,
                    "parameters": {
                        "max_length": max_length,
                        "min_length": 20
                    }
                }

                response = requests.post(API_URL, headers=headers, json=payload)
                result = response.json()

                if isinstance(result, list) and len(result) > 0:
                    summary = result[0].get("summary_text", "")
                    return summary[:max_length]

            except Exception as e:
                print(f"Hugging Face API error: {e}")
                # Fallback to word-based summary
                return self._fallback_summary(content)
        """

        # For now, use fallback summary (first 20 words)
        return self._fallback_summary(content)

    def _fallback_summary(self, content: str) -> str:
        """
        Fallback summary method that extracts first 20 words.
        Used when AI API is not available or fails.

        Args:
            content: The text content to summarize

        Returns:
            First 20 words of the content with ellipsis
        """
        words = content.split()
        summary_words = words[:20]
        summary = " ".join(summary_words)
        if len(words) > 20:
            summary += "..."
        return summary

    def generate_embedding(self, text: str) -> list:
        """
        Generate embeddings for the given text.
        Useful for semantic search and similarity matching.

        Args:
            text: The text to generate embeddings for

        Returns:
            A list of floats representing the embedding vector
        """

        # STUB: Return empty list for now
        # This is a placeholder for future embedding functionality

        # TODO: Implement embedding generation
        # Example with OpenAI:
        """
        if self.provider == "openai" and self.api_key:
            try:
                from openai import OpenAI
                client = OpenAI(api_key=self.api_key)

                response = client.embeddings.create(
                    model="text-embedding-3-small",
                    input=text
                )

                return response.data[0].embedding

            except Exception as e:
                print(f"Embedding error: {e}")
                return []
        """

        return []


# Singleton instance for easy access
_ai_client = None


def get_ai_client(provider: str = "openai") -> AIClient:
    """
    Get or create a singleton AI client instance.

    Args:
        provider: The AI provider to use

    Returns:
        AIClient instance
    """
    global _ai_client
    if _ai_client is None:
        _ai_client = AIClient(provider=provider)
    return _ai_client


def generate_summary(content: str) -> str:
    """
    Convenience function to generate a summary.

    Args:
        content: The text content to summarize

    Returns:
        A concise summary of the content
    """
    client = get_ai_client()
    return client.generate_summary(content)


# Example usage:
if __name__ == "__main__":
    # Test the AI client
    sample_text = """
    Machine learning is a subset of artificial intelligence that enables
    systems to learn and improve from experience without being explicitly
    programmed. It focuses on developing computer programs that can access
    data and use it to learn for themselves.
    """

    client = get_ai_client()
    summary = client.generate_summary(sample_text)
    print(f"Summary: {summary}")

    # Test with different content
    sample_text2 = """
    FastAPI is a modern, fast web framework for building APIs with Python
    based on standard Python type hints. It's designed to be easy to use
    and learn while providing high performance comparable to NodeJS and Go.
    """

    summary2 = generate_summary(sample_text2)
    print(f"Summary 2: {summary2}")
