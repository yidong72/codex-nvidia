#!/usr/bin/env python3
"""Test Claude Extended Thinking via NVIDIA API"""

from openai import OpenAI
import json

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com"
MODEL = "aws/anthropic/claude-opus-4-5"

def test_extended_thinking():
    """Test Extended Thinking with Claude Opus 4.5"""
    print("="*70)
    print("Testing Claude Extended Thinking via NVIDIA API")
    print("="*70)
    print(f"Model: {MODEL}")
    print(f"API: {BASE_URL}")
    print()

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = """Solve this logic puzzle step by step:

Three friends - Alice, Bob, and Carol - each have a different pet (cat, dog, bird).
Clues:
1. Alice doesn't have a cat
2. Bob has either a dog or a bird
3. Carol doesn't have a bird

Who has which pet?"""

    # Test 1: WITH Extended Thinking
    print("Test 1: WITH Extended Thinking (budget_tokens=31999)")
    print("-"*70)

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": test_prompt}],
            extra_body={
                "thinking": {
                    "type": "enabled",
                    "budget_tokens": 31999
                }
            },
            temperature=1,
            max_tokens=35000  # Must be > budget_tokens
        )

        print("✓ Request succeeded!")

        content = response.choices[0].message.content
        print(f"\nResponse length: {len(content)} characters")
        print(f"\nResponse preview:")
        print("-"*70)
        print(content[:400])
        if len(content) > 400:
            print(f"... (truncated, total: {len(content)} chars)")
        print("-"*70)

        # Check response object for thinking content
        print("\nChecking for thinking content in response...")
        response_dict = response.model_dump()

        if 'reasoning_content' in str(response_dict):
            print("✓ Found 'reasoning_content' in response!")
        if 'thinking_blocks' in str(response_dict):
            print("✓ Found 'thinking_blocks' in response!")
        if 'thinking' in str(response_dict):
            print("✓ Found 'thinking' in response!")

        # Print full response structure (for debugging)
        print(f"\nFull response keys: {list(response_dict.keys())}")

        return True

    except Exception as e:
        print(f"✗ Request failed!")
        print(f"Error: {str(e)}")
        print(f"Error type: {type(e).__name__}")
        return False

def test_without_thinking():
    """Test WITHOUT Extended Thinking for comparison"""
    print("\n\n" + "="*70)
    print("Test 2: WITHOUT Extended Thinking (for comparison)")
    print("="*70)

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = "What is 2+2? Just answer briefly."

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": test_prompt}],
            temperature=1,
            max_tokens=100
        )

        print("✓ Request succeeded!")

        content = response.choices[0].message.content
        print(f"\nResponse: {content}")
        print(f"Response length: {len(content)} characters")

        return True

    except Exception as e:
        print(f"✗ Request failed!")
        print(f"Error: {str(e)}")
        return False

def test_with_different_formats():
    """Test different ways to send the thinking parameter"""
    print("\n\n" + "="*70)
    print("Test 3: Testing Different API Format Options")
    print("="*70)

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    formats = [
        {
            "name": "Format 1: extra_body with thinking",
            "kwargs": {
                "model": MODEL,
                "messages": [{"role": "user", "content": "Count from 1 to 3"}],
                "extra_body": {
                    "thinking": {"type": "enabled", "budget_tokens": 10000}
                },
                "temperature": 1,
                "max_tokens": 15000
            }
        },
        {
            "name": "Format 2: Direct thinking parameter",
            "kwargs": {
                "model": MODEL,
                "messages": [{"role": "user", "content": "Count from 1 to 3"}],
                "thinking": {"type": "enabled", "budget_tokens": 10000},
                "temperature": 1,
                "max_tokens": 15000
            }
        }
    ]

    for fmt in formats:
        print(f"\n{fmt['name']}")
        print("-"*70)

        try:
            response = client.chat.completions.create(**fmt['kwargs'])
            print(f"✓ SUCCESS! Response: {response.choices[0].message.content[:100]}")
        except Exception as e:
            print(f"✗ FAILED! Error: {str(e)[:100]}")

def main():
    print("NVIDIA API - Claude Extended Thinking Test Suite")
    print()

    # Run tests
    test1 = test_extended_thinking()
    test2 = test_without_thinking()
    test3 = test_with_different_formats()

    # Summary
    print("\n\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Extended Thinking Test: {'✓ PASS' if test1 else '✗ FAIL'}")
    print(f"Without Thinking Test: {'✓ PASS' if test2 else '✗ FAIL'}")
    print()
    print("If Extended Thinking test passed, Claude DOES support thinking mode!")
    print("="*70)

if __name__ == "__main__":
    main()
