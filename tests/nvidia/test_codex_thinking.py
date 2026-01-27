#!/usr/bin/env python3
"""Test GPT-5.2 Codex thinking mode support via NVIDIA API"""

from openai import OpenAI
import time

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com"
MODEL = "azure/openai/gpt-5.2-codex"

def test_reasoning_effort():
    """Test OpenAI-style reasoning_effort parameter"""
    print("="*70)
    print("Test 1: Reasoning Effort (OpenAI/GPT style)")
    print("="*70)
    print(f"Model: {MODEL}")
    print()

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = """Write a Python function to check if a number is prime.
Think about edge cases and optimization."""

    levels = ["low", "medium", "high"]
    results = []

    for level in levels:
        print(f"\nTesting reasoning_effort='{level}'")
        print("-"*70)

        try:
            start = time.time()
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": test_prompt}],
                extra_body={
                    "reasoning_effort": level
                },
                max_tokens=500
            )
            elapsed = time.time() - start

            content = response.choices[0].message.content
            print(f"✓ SUCCESS! ({elapsed:.2f}s)")
            print(f"Response length: {len(content)} chars")
            print(f"Preview: {content[:150]}...")

            results.append({
                "level": level,
                "success": True,
                "time": elapsed,
                "length": len(content)
            })

        except Exception as e:
            print(f"✗ FAILED!")
            error_msg = str(e)
            print(f"Error: {error_msg[:200]}")

            results.append({
                "level": level,
                "success": False,
                "error": error_msg
            })

    # Summary
    print("\n" + "="*70)
    print("REASONING EFFORT SUMMARY")
    print("="*70)
    passed = sum(1 for r in results if r.get('success'))
    print(f"Passed: {passed}/{len(results)}")

    for r in results:
        if r.get('success'):
            print(f"  ✓ {r['level']}: {r['time']:.2f}s, {r['length']} chars")
        else:
            print(f"  ✗ {r['level']}: {r.get('error', 'Unknown error')[:50]}")

    return passed > 0

def test_extended_thinking():
    """Test Anthropic-style extended thinking parameter"""
    print("\n\n" + "="*70)
    print("Test 2: Extended Thinking (Anthropic/Claude style)")
    print("="*70)
    print(f"Model: {MODEL}")
    print()

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = """Write a Python function to check if a number is prime.
Think about edge cases and optimization."""

    budgets = [10000, 20000, 31999]
    results = []

    for budget in budgets:
        print(f"\nTesting thinking budget={budget}")
        print("-"*70)

        try:
            start = time.time()
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": test_prompt}],
                extra_body={
                    "thinking": {
                        "type": "enabled",
                        "budget_tokens": budget
                    }
                },
                temperature=1,
                max_tokens=budget + 5000
            )
            elapsed = time.time() - start

            content = response.choices[0].message.content
            print(f"✓ SUCCESS! ({elapsed:.2f}s)")
            print(f"Response length: {len(content)} chars")
            print(f"Preview: {content[:150]}...")

            # Check for thinking content
            response_dict = response.model_dump()
            has_thinking = 'thinking' in str(response_dict) or 'reasoning_content' in str(response_dict)
            if has_thinking:
                print("✓ Found thinking/reasoning content in response!")

            results.append({
                "budget": budget,
                "success": True,
                "time": elapsed,
                "length": len(content),
                "has_thinking": has_thinking
            })

        except Exception as e:
            print(f"✗ FAILED!")
            error_msg = str(e)
            print(f"Error: {error_msg[:200]}")

            results.append({
                "budget": budget,
                "success": False,
                "error": error_msg
            })

    # Summary
    print("\n" + "="*70)
    print("EXTENDED THINKING SUMMARY")
    print("="*70)
    passed = sum(1 for r in results if r.get('success'))
    print(f"Passed: {passed}/{len(results)}")

    for r in results:
        if r.get('success'):
            thinking_str = " (with thinking content)" if r.get('has_thinking') else ""
            print(f"  ✓ budget={r['budget']}: {r['time']:.2f}s, {r['length']} chars{thinking_str}")
        else:
            print(f"  ✗ budget={r['budget']}: {r.get('error', 'Unknown error')[:50]}")

    return passed > 0

def test_without_thinking():
    """Test without any thinking parameters (baseline)"""
    print("\n\n" + "="*70)
    print("Test 3: Baseline (No Thinking Parameters)")
    print("="*70)
    print(f"Model: {MODEL}")
    print()

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    test_prompt = "Write a Python function to check if a number is prime."

    try:
        start = time.time()
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": test_prompt}],
            max_tokens=500
        )
        elapsed = time.time() - start

        content = response.choices[0].message.content
        print(f"✓ SUCCESS! ({elapsed:.2f}s)")
        print(f"Response length: {len(content)} chars")
        print(f"\nResponse:")
        print("-"*70)
        print(content[:400])
        if len(content) > 400:
            print(f"... (truncated)")
        print("-"*70)

        return True

    except Exception as e:
        print(f"✗ FAILED!")
        print(f"Error: {str(e)}")
        return False

def main():
    print("GPT-5.2 Codex - Thinking Mode Detection")
    print("Testing via NVIDIA Inference API")
    print()

    # Run all tests
    test1 = test_reasoning_effort()
    test2 = test_extended_thinking()
    test3 = test_without_thinking()

    # Final summary
    print("\n\n" + "="*70)
    print("FINAL SUMMARY")
    print("="*70)
    print(f"Reasoning Effort (GPT style): {'✓ SUPPORTED' if test1 else '✗ NOT SUPPORTED'}")
    print(f"Extended Thinking (Claude style): {'✓ SUPPORTED' if test2 else '✗ NOT SUPPORTED'}")
    print(f"Baseline (no thinking): {'✓ WORKS' if test3 else '✗ FAILED'}")
    print()

    if test1:
        print("✓ GPT-5.2 Codex supports OpenAI-style reasoning_effort!")
        print("  Use: reasoning_effort='low'/'medium'/'high'")
    elif test2:
        print("✓ GPT-5.2 Codex supports Anthropic-style extended thinking!")
        print("  Use: thinking={'type': 'enabled', 'budget_tokens': 31999}")
    elif test3:
        print("⚠ GPT-5.2 Codex works but doesn't support special thinking modes")
    else:
        print("✗ GPT-5.2 Codex appears to have issues")

    print("="*70)

if __name__ == "__main__":
    main()
