import os
from anthropic import Anthropic
from dotenv import load_dotenv


def main():
    # Load environment variables from .env file
    load_dotenv()

    # Initialize Anthropic client
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

    client = Anthropic(api_key=api_key)

    # Make a simple API call
    print("Making API call to Anthropic...")
    message = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": "Hello! Please respond with a brief greeting."}
        ]
    )

    # Print the response
    print("\nResponse from Claude:")
    print(message.content[0].text)
    print(f"\nTokens used - Input: {message.usage.input_tokens}, Output: {message.usage.output_tokens}")


if __name__ == "__main__":
    main()
