#!/usr/bin/env python3
"""Test GPT-5.2 Codex using Responses API (correct API for this model)"""

from openai import OpenAI
import time

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com/v1"
MODEL = "azure/openai/gpt-5.2-codex"

def test_responses_api_basic():
    """Test basic Responses API"""
    print("="*70)
    print("Test 1: Basic Responses API (No Special Thinking Params)")
    print("="*70)
    print(f"Model: {MODEL}")
    print(f"API: Responses API")
    print()

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = """Write a Python function to check if a number is prime.
Think about edge cases and optimization."""

    try:
        start = time.time()
        response = client.responses.create(
            model=MODEL,
            input=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": test_prompt
                        }
                    ]
                }
            ]
        )
        elapsed = time.time() - start

        print(f"✓ SUCCESS! ({elapsed:.2f}s)")
        print(f"\nResponse structure:")
        print(f"  - Number of outputs: {len(response.output)}")

        # Check output[0] for reasoning
        if len(response.output) > 0:
            output0 = response.output[0]
            print(f"\nOutput[0] (reasoning):")
            print(f"  - Type: {output0.type if hasattr(output0, 'type') else 'unknown'}")
            if hasattr(output0, 'content') and len(output0.content) > 0:
                content0 = output0.content[0]
                if hasattr(content0, 'text'):
                    print(f"  - Text length: {len(content0.text)} chars")
                    print(f"  - Preview: {content0.text[:200]}...")
                elif hasattr(content0, 'thinking'):
                    print(f"  - Thinking length: {len(content0.thinking)} chars")
                    print(f"  - Preview: {content0.thinking[:200]}...")

        # Check output[1] for final message
        if len(response.output) > 1:
            output1 = response.output[1]
            print(f"\nOutput[1] (final message):")
            print(f"  - Type: {output1.type if hasattr(output1, 'type') else 'unknown'}")
            if hasattr(output1, 'content') and len(output1.content) > 0:
                content1 = output1.content[0]
                if hasattr(content1, 'text'):
                    print(f"  - Text length: {len(content1.text)} chars")
                    print(f"  - Preview: {content1.text[:300]}...")

        # Print full response for analysis
        print(f"\n" + "-"*70)
        print("Full response attributes:")
        print(dir(response))

        return True

    except Exception as e:
        print(f"✗ FAILED!")
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_responses_with_thinking_budget():
    """Test Responses API with thinking budget parameter"""
    print("\n\n" + "="*70)
    print("Test 2: Responses API with Thinking Budget")
    print("="*70)

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = "Solve: What is 15 + 27? Show your reasoning."

    budgets = [5000, 10000, 20000]

    for budget in budgets:
        print(f"\nTesting with thinking_budget={budget}")
        print("-"*70)

        try:
            response = client.responses.create(
                model=MODEL,
                input=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "input_text",
                                "text": test_prompt
                            }
                        ]
                    }
                ],
                thinking_budget=budget  # Try this parameter
            )

            print(f"✓ SUCCESS with thinking_budget={budget}")
            print(f"  Outputs: {len(response.output)}")

        except Exception as e:
            error_msg = str(e)
            if "thinking_budget" in error_msg or "unexpected" in error_msg:
                print(f"✗ thinking_budget not supported: {error_msg[:100]}")
            else:
                print(f"✗ Error: {error_msg[:100]}")

def test_responses_with_reasoning_effort():
    """Test Responses API with reasoning_effort parameter"""
    print("\n\n" + "="*70)
    print("Test 3: Responses API with Reasoning Effort")
    print("="*70)

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = "Count from 1 to 5."

    levels = ["low", "medium", "high"]

    for level in levels:
        print(f"\nTesting with reasoning_effort='{level}'")
        print("-"*70)

        try:
            response = client.responses.create(
                model=MODEL,
                input=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "input_text",
                                "text": test_prompt
                            }
                        ]
                    }
                ],
                reasoning_effort=level  # Try this parameter
            )

            print(f"✓ SUCCESS with reasoning_effort='{level}'")
            print(f"  Outputs: {len(response.output)}")

        except Exception as e:
            error_msg = str(e)
            if "reasoning_effort" in error_msg or "unexpected" in error_msg:
                print(f"✗ reasoning_effort not supported: {error_msg[:100]}")
            else:
                print(f"✗ Error: {error_msg[:100]}")

def analyze_response_structure():
    """Detailed analysis of response structure"""
    print("\n\n" + "="*70)
    print("Test 4: Detailed Response Structure Analysis")
    print("="*70)

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    try:
        response = client.responses.create(
            model=MODEL,
            input=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": "What is 2+2? Think step by step."
                        }
                    ]
                }
            ]
        )

        print("✓ Response received")
        print("\nAnalyzing response structure...")
        print("-"*70)

        # Convert to dict for inspection
        response_dict = response.model_dump() if hasattr(response, 'model_dump') else response.__dict__

        import json
        print(json.dumps(response_dict, indent=2, default=str)[:2000])
        print("\n... (showing first 2000 chars)")

        # Check for reasoning/thinking indicators
        response_str = str(response_dict)
        print(f"\nSearching for reasoning indicators...")
        print(f"  'reasoning' in response: {'reasoning' in response_str}")
        print(f"  'thinking' in response: {'thinking' in response_str}")
        print(f"  'thought' in response: {'thought' in response_str}")

        return True

    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def main():
    print("GPT-5.2 Codex - Responses API Testing")
    print("Detecting Thinking/Reasoning Support")
    print()

    # Run tests
    test1 = test_responses_api_basic()
    if test1:  # Only continue if basic test works
        test2 = test_responses_with_thinking_budget()
        test3 = test_responses_with_reasoning_effort()
        test4 = analyze_response_structure()

    # Summary
    print("\n\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print(f"Responses API works: {'✓ YES' if test1 else '✗ NO'}")
    print()
    if test1:
        print("✓ GPT-5.2 Codex uses Responses API (not Chat Completions)")
        print("✓ Check output[0] and output[1] structure for reasoning content")
        print()
        print("Note: The example file comment says:")
        print("  'output[0] for reasoning and output[1] for the message'")
        print()
        print("This suggests the model HAS built-in reasoning in output[0]!")
    print("="*70)

if __name__ == "__main__":
    main()
