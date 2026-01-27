#!/usr/bin/env python3
"""Test all NVIDIA API models to verify they work correctly."""

from openai import OpenAI
import sys

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com"

# Test models
MODELS = [
    {
        "name": "Claude Opus 4.5",
        "slug": "aws/anthropic/claude-opus-4-5",
        "base_url": BASE_URL,
        "test_prompt": "Write a one-line Python function to add two numbers."
    },
    {
        "name": "GPT-OSS 120B",
        "slug": "nvidia/openai/gpt-oss-120b",
        "base_url": BASE_URL,
        "test_prompt": "Write a one-line Python function to add two numbers."
    },
    {
        "name": "GPT-5.2 Codex",
        "slug": "azure/openai/gpt-5.2-codex",
        "base_url": BASE_URL + "/v1",
        "test_prompt": "Write a one-line Python function to add two numbers.",
        "use_responses_api": True  # This model uses different API
    }
]

def test_chat_model(model_info):
    """Test a model using Chat Completions API."""
    print(f"\n{'='*60}")
    print(f"Testing: {model_info['name']}")
    print(f"Model: {model_info['slug']}")
    print(f"Base URL: {model_info['base_url']}")
    print('='*60)

    try:
        client = OpenAI(
            api_key=API_KEY,
            base_url=model_info['base_url']
        )

        print(f"Sending request...")
        response = client.chat.completions.create(
            model=model_info['slug'],
            messages=[
                {
                    "role": "user",
                    "content": model_info['test_prompt']
                }
            ],
            temperature=0.7,
            max_tokens=128
        )

        result = response.choices[0].message.content
        print(f"\n✓ SUCCESS!")
        print(f"Response: {result[:200]}")  # First 200 chars
        if len(result) > 200:
            print(f"... (truncated, total length: {len(result)})")
        return True

    except Exception as e:
        print(f"\n✗ FAILED!")
        print(f"Error: {str(e)}")
        return False

def test_responses_model(model_info):
    """Test a model using Responses API (GPT-5.2-codex)."""
    print(f"\n{'='*60}")
    print(f"Testing: {model_info['name']}")
    print(f"Model: {model_info['slug']}")
    print(f"Base URL: {model_info['base_url']}")
    print(f"API Type: Responses API")
    print('='*60)

    try:
        client = OpenAI(
            api_key=API_KEY,
            base_url=model_info['base_url']
        )

        print(f"Sending request...")
        response = client.responses.create(
            model=model_info['slug'],
            input=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": model_info['test_prompt']
                        }
                    ]
                }
            ]
        )

        # The response has output[0] for reasoning and output[1] for the message
        result = response.output[1].content[0].text if len(response.output) > 1 else response.output[0].content[0].text
        print(f"\n✓ SUCCESS!")
        print(f"Response: {result[:200]}")  # First 200 chars
        if len(result) > 200:
            print(f"... (truncated, total length: {len(result)})")
        return True

    except Exception as e:
        print(f"\n✗ FAILED!")
        print(f"Error: {str(e)}")
        print("\nNote: This model might not support Responses API. Trying Chat Completions API...")
        # Try with chat completions instead
        return test_chat_model(model_info)

def main():
    print("NVIDIA API Models Test")
    print(f"API Key: {API_KEY[:10]}...{API_KEY[-10:]}")
    print(f"Testing {len(MODELS)} models")

    results = []

    for model_info in MODELS:
        if model_info.get('use_responses_api'):
            success = test_responses_model(model_info)
        else:
            success = test_chat_model(model_info)

        results.append({
            'name': model_info['name'],
            'slug': model_info['slug'],
            'success': success
        })

    # Summary
    print(f"\n\n{'='*60}")
    print("TEST SUMMARY")
    print('='*60)

    for result in results:
        status = "✓ PASS" if result['success'] else "✗ FAIL"
        print(f"{status}: {result['name']}")
        print(f"       ({result['slug']})")

    total = len(results)
    passed = sum(1 for r in results if r['success'])
    print(f"\nTotal: {passed}/{total} passed")

    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
