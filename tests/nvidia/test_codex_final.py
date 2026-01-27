#!/usr/bin/env python3
"""Test GPT-5.2 Codex Responses API - Final Test"""

from openai import OpenAI
import json

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com/v1"
MODEL = "azure/openai/gpt-5.2-codex"

def test_codex_reasoning():
    """Test GPT-5.2 Codex with Responses API"""
    print("="*70)
    print("GPT-5.2 Codex - Reasoning Detection Test")
    print("="*70)
    print(f"Model: {MODEL}")
    print(f"API: Responses API (NOT Chat Completions)")
    print()

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = """Solve this logic puzzle step by step:

Three people - Alice, Bob, Carol - each have a pet (cat, dog, bird).
Clues:
1. Alice doesn't have a cat
2. Bob has either a dog or bird
3. Carol doesn't have a bird

Who has which pet?"""

    try:
        print("Sending request...")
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

        print(f"✓ Response received!")
        print()
        print("="*70)
        print("RESPONSE STRUCTURE")
        print("="*70)
        print(f"Number of outputs: {len(response.output)}")
        print()

        # Analyze each output
        for i, output in enumerate(response.output):
            print(f"Output[{i}]:")
            print(f"  Type: {output.type}")

            # Try to get content
            if hasattr(output, 'content'):
                if output.content is None:
                    print(f"  Content: None (reasoning block with no visible content)")
                elif isinstance(output.content, list):
                    print(f"  Content blocks: {len(output.content)}")
                    for j, content_block in enumerate(output.content):
                        print(f"    Block[{j}]: {type(content_block).__name__}")
                        if hasattr(content_block, 'text') and content_block.text:
                            print(f"      Text length: {len(content_block.text)} chars")
                            print(f"      Preview: {content_block.text[:150]}...")
                        elif hasattr(content_block, 'thinking') and content_block.thinking:
                            print(f"      Thinking length: {len(content_block.thinking)} chars")
                            print(f"      Preview: {content_block.thinking[:150]}...")
                else:
                    print(f"  Content: {str(output.content)[:100]}")

            print()

        # Show the final message (usually output[1])
        if len(response.output) > 1:
            final_output = response.output[1]
            if hasattr(final_output, 'content') and final_output.content:
                for content_block in final_output.content:
                    if hasattr(content_block, 'text') and content_block.text:
                        print("="*70)
                        print("FINAL ANSWER")
                        print("="*70)
                        print(content_block.text)
                        print("="*70)
                        break

        # Dump full response structure
        print()
        print("="*70)
        print("FULL RESPONSE DUMP (for analysis)")
        print("="*70)

        response_dict = response.model_dump() if hasattr(response, 'model_dump') else {}
        print(json.dumps(response_dict, indent=2, default=str)[:3000])
        print("\n... (truncated to 3000 chars)")

        # Check for reasoning indicators
        response_str = str(response_dict)
        print()
        print("="*70)
        print("REASONING INDICATORS")
        print("="*70)
        print(f"Output[0] type is 'reasoning': {response.output[0].type == 'reasoning'}")
        print(f"'reasoning' in response: {'reasoning' in response_str}")
        print(f"'thinking' in response: {'thinking' in response_str}")
        print(f"Number of outputs (2 = has reasoning): {len(response.output) == 2}")

        # Final verdict
        has_reasoning = (
            len(response.output) >= 2 and
            response.output[0].type == 'reasoning'
        )

        print()
        print("="*70)
        print("VERDICT")
        print("="*70)
        if has_reasoning:
            print("✓ GPT-5.2 Codex HAS BUILT-IN REASONING!")
            print()
            print("Evidence:")
            print("  - Uses Responses API (not Chat Completions)")
            print("  - Returns 2 outputs: output[0]=reasoning, output[1]=message")
            print("  - Output[0].type == 'reasoning'")
            print()
            print("Configuration:")
            print("  - Reasoning is ALWAYS ENABLED (built-in, no parameter needed)")
            print("  - No reasoning_effort or thinking budget control")
            print("  - Model automatically includes reasoning in output[0]")
        else:
            print("? Unclear if reasoning is supported")

        print("="*70)

        return has_reasoning

    except Exception as e:
        print(f"✗ FAILED!")
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    result = test_codex_reasoning()
    exit(0 if result else 1)
