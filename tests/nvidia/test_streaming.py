#!/usr/bin/env python3
"""Test streaming with NVIDIA API models."""

from openai import OpenAI
import sys

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com"

def test_streaming(model_slug, model_name):
    """Test streaming for a model."""
    print(f"\n{'='*60}")
    print(f"Testing Streaming: {model_name}")
    print(f"Model: {model_slug}")
    print('='*60)

    try:
        client = OpenAI(
            api_key=API_KEY,
            base_url=BASE_URL
        )

        print(f"Sending streaming request...")
        print(f"Response: ", end='', flush=True)

        stream = client.chat.completions.create(
            model=model_slug,
            messages=[
                {
                    "role": "user",
                    "content": "Count from 1 to 5, one number per line."
                }
            ],
            temperature=0.7,
            max_tokens=50,
            stream=True
        )

        chunk_count = 0
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                print(chunk.choices[0].delta.content, end="", flush=True)
                chunk_count += 1

        print(f"\n\n✓ SUCCESS! Received {chunk_count} chunks")
        return True

    except Exception as e:
        print(f"\n\n✗ FAILED!")
        print(f"Error: {str(e)}")
        return False

def main():
    print("NVIDIA API Streaming Test")
    print(f"API Key: {API_KEY[:10]}...{API_KEY[-10:]}")

    models = [
        ("aws/anthropic/claude-opus-4-5", "Claude Opus 4.5"),
        ("nvidia/openai/gpt-oss-120b", "GPT-OSS 120B"),
    ]

    results = []
    for slug, name in models:
        success = test_streaming(slug, name)
        results.append((name, success))

    # Summary
    print(f"\n\n{'='*60}")
    print("STREAMING TEST SUMMARY")
    print('='*60)

    for name, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{status}: {name}")

    passed = sum(1 for _, success in results if success)
    print(f"\nTotal: {passed}/{len(results)} passed")

    return 0 if passed == len(results) else 1

if __name__ == "__main__":
    sys.exit(main())
