"""
Utility functions for the Synapse backend.
"""

from ai_client import generate_summary as ai_generate_summary


def create_summary(content: str, use_ai: bool = True) -> str:
    """
    Creates a short summary from the content using AI or fallback method.

    By default, attempts to use AI client for intelligent summarization.
    Falls back to simple word extraction if AI is unavailable.

    Args:
        content (str): The full content text to summarize
        use_ai (bool): Whether to use AI for summarization (default: True)

    Returns:
        str: A concise summary of the content
    """
    if use_ai:
        try:
            # Use AI client to generate intelligent summary
            return ai_generate_summary(content)
        except Exception as e:
            print(f"AI summary failed, using fallback: {e}")
            # Fall back to simple word-based summary
            return _fallback_summary(content)
    else:
        # Use simple word-based summary
        return _fallback_summary(content)


def _fallback_summary(content: str) -> str:
    """
    Fallback summary method that extracts first 20 words.
    Used when AI is not available or disabled.

    Args:
        content (str): The full content text to summarize

    Returns:
        str: A summary containing the first 20 words of the content
    """
    # Split content into words
    words = content.split()

    # Take first 20 words (or fewer if content is shorter)
    summary_words = words[:20]

    # Join words back together and add ellipsis if truncated
    summary = " ".join(summary_words)
    if len(words) > 20:
        summary += "..."

    return summary
