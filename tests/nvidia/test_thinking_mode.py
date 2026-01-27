#!/usr/bin/env python3
"""Test thinking/reasoning mode support for NVIDIA models."""

from openai import OpenAI
import json

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com"

MODELS = [
    {
        "name": "Claude Opus 4.5",
        "slug": "aws/anthropic/claude-opus-4-5",
    },
    {
        "name": "GPT-OSS 120B",
        "slug": "nvidia/openai/gpt-oss-120b",
    },
    {
        "name": "GPT-5.2 Codex",
        "slug": "azure/openai/gpt-5.2-codex",
    }
]

def test_thinking_mode(model_info):
    """Test if model supports thinking/reasoning parameters."""
    print(f"\n{'='*70}")
    print(f"Testing Thinking Mode: {model_info['name']}")
    print(f"Model: {model_info['slug']}")
    print('='*70)

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    # Test 1: Check if 'reasoning_effort' parameter is supported
    print("\nTest 1: Testing 'reasoning_effort' parameter...")
    try:
        response = client.chat.completions.create(
            model=model_info['slug'],
            messages=[{"role": "user", "content": "Solve: What is 7 * 8?"}],
            reasoning_effort="high",
            max_tokens=100
        )
        print("✓ 'reasoning_effort' parameter accepted")
        print(f"  Response: {response.choices[0].message.content[:100]}")
        reasoning_effort_supported = True
    except Exception as e:
        error_msg = str(e)
        if "reasoning_effort" in error_msg or "not supported" in error_msg.lower():
            print(f"✗ 'reasoning_effort' not supported: {error_msg[:100]}")
        else:
            print(f"? Unexpected error: {error_msg[:100]}")
        reasoning_effort_supported = False

    # Test 2: Check response for thinking content
    print("\nTest 2: Checking for thinking/reasoning in response...")
    try:
        response = client.chat.completions.create(
            model=model_info['slug'],
            messages=[{"role": "user", "content": "Think step by step: What is 15 + 27?"}],
            max_tokens=200
        )

        # Check if response has thinking/reasoning fields
        has_thinking = False
        response_dict = response.model_dump()

        # Check for common thinking fields
        if 'thinking' in str(response_dict):
            print("✓ Found 'thinking' in response structure")
            has_thinking = True
        elif 'reasoning' in str(response_dict):
            print("✓ Found 'reasoning' in response structure")
            has_thinking = True
        else:
            print("✗ No thinking/reasoning fields in response structure")

        # Show response content
        content = response.choices[0].message.content
        print(f"  Response preview: {content[:150]}...")

    except Exception as e:
        print(f"✗ Error checking response: {str(e)[:100]}")
        has_thinking = False

    # Test 3: Try different reasoning levels
    print("\nTest 3: Testing different reasoning levels...")
    reasoning_levels = ["low", "medium", "high"]
    supported_levels = []

    for level in reasoning_levels:
        try:
            response = client.chat.completions.create(
                model=model_info['slug'],
                messages=[{"role": "user", "content": "What is 2+2?"}],
                reasoning_effort=level,
                max_tokens=50
            )
            supported_levels.append(level)
            print(f"  ✓ '{level}' reasoning level works")
        except Exception as e:
            if "reasoning" not in str(e).lower():
                # If error is not about reasoning, level might work
                print(f"  ? '{level}' - unclear (error: {str(e)[:50]})")
            else:
                print(f"  ✗ '{level}' not supported")

    # Test 4: Check model info endpoint if available
    print("\nTest 4: Checking model capabilities...")
    try:
        # Try to get model info
        models_list = client.models.list()
        model_info_found = False
        for m in models_list:
            if hasattr(m, 'id') and model_info['slug'] in m.id:
                print(f"  ✓ Found model info: {m.id}")
                if hasattr(m, 'capabilities'):
                    print(f"    Capabilities: {m.capabilities}")
                model_info_found = True
                break
        if not model_info_found:
            print("  - Model info not available via API")
    except Exception as e:
        print(f"  - Could not fetch model info: {str(e)[:50]}")

    return {
        'name': model_info['name'],
        'slug': model_info['slug'],
        'reasoning_effort_supported': reasoning_effort_supported,
        'has_thinking_fields': has_thinking,
        'supported_levels': supported_levels
    }

def main():
    print("="*70)
    print("NVIDIA Models - Thinking/Reasoning Mode Test")
    print("="*70)
    print(f"API Key: {API_KEY[:10]}...{API_KEY[-10:]}")

    results = []
    for model_info in MODELS:
        result = test_thinking_mode(model_info)
        results.append(result)

    # Summary
    print(f"\n\n{'='*70}")
    print("THINKING MODE SUPPORT SUMMARY")
    print('='*70)

    for result in results:
        print(f"\n{result['name']} ({result['slug']}):")
        print(f"  Reasoning Effort Parameter: {'✓ YES' if result['reasoning_effort_supported'] else '✗ NO'}")
        print(f"  Thinking Fields in Response: {'✓ YES' if result['has_thinking_fields'] else '✗ NO'}")
        if result['supported_levels']:
            print(f"  Supported Levels: {', '.join(result['supported_levels'])}")
        else:
            print(f"  Supported Levels: None detected")

    print("\n" + "="*70)
    print("RECOMMENDATION FOR models.json CONFIGURATION")
    print("="*70)

    for result in results:
        print(f"\n{result['name']}:")
        if result['reasoning_effort_supported'] or result['has_thinking_fields']:
            print("  supports_reasoning_summaries: true")
            print("  reasoning_summary_format: 'experimental' or 'none'")
            if result['supported_levels']:
                print(f"  default_reasoning_level: '{result['supported_levels'][1] if len(result['supported_levels']) > 1 else result['supported_levels'][0]}'")
                print(f"  supported_reasoning_levels: [")
                for level in result['supported_levels']:
                    print(f"    {{ effort: '{level}', description: '...' }}")
                print(f"  ]")
        else:
            print("  supports_reasoning_summaries: false")
            print("  reasoning_summary_format: 'none'")
            print("  supported_reasoning_levels: []")

if __name__ == "__main__":
    main()
