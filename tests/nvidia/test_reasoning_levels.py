#!/usr/bin/env python3
"""Test all reasoning levels for GPT-OSS 120B model."""

from openai import OpenAI
import time

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com"
MODEL = "nvidia/openai/gpt-oss-120b"

def test_reasoning_level(level, prompt):
    """Test a specific reasoning level."""
    print(f"\n{'='*70}")
    print(f"Testing Reasoning Level: {level.upper()}")
    print('='*70)

    try:
        client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

        start_time = time.time()
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            reasoning_effort=level,
            max_tokens=300,
            temperature=0.7
        )
        elapsed = time.time() - start_time

        content = response.choices[0].message.content

        print(f"✓ SUCCESS!")
        print(f"Response time: {elapsed:.2f}s")
        print(f"Response length: {len(content)} characters")
        print(f"\nResponse preview:")
        print("-" * 70)
        print(content[:400])
        if len(content) > 400:
            print(f"... (truncated, total: {len(content)} chars)")
        print("-" * 70)

        return True, elapsed, len(content)

    except Exception as e:
        print(f"✗ FAILED!")
        print(f"Error: {str(e)}")
        return False, 0, 0

def main():
    print("="*70)
    print("GPT-OSS 120B - Reasoning Levels Test")
    print("="*70)
    print(f"Model: {MODEL}")
    print(f"API Key: {API_KEY[:10]}...{API_KEY[-10:]}")

    # Test prompt that benefits from reasoning
    test_prompt = """Solve this logic puzzle step by step:

Three friends - Alice, Bob, and Carol - each have a different pet (cat, dog, bird).
Clues:
1. Alice doesn't have a cat
2. Bob has either a dog or a bird
3. Carol doesn't have a bird

Who has which pet?"""

    levels = ["low", "medium", "high"]
    results = []

    print("\n" + "="*70)
    print("RUNNING TESTS")
    print("="*70)

    for level in levels:
        success, elapsed, length = test_reasoning_level(level, test_prompt)
        results.append({
            'level': level,
            'success': success,
            'time': elapsed,
            'length': length
        })

    # Summary
    print(f"\n\n{'='*70}")
    print("REASONING LEVELS TEST SUMMARY")
    print('='*70)

    print(f"\nModel: {MODEL}")
    print(f"\nResults:")
    print(f"{'Level':<10} {'Status':<10} {'Time':<15} {'Response Length':<15}")
    print("-" * 70)

    for result in results:
        status = "✓ PASS" if result['success'] else "✗ FAIL"
        time_str = f"{result['time']:.2f}s" if result['success'] else "N/A"
        length_str = f"{result['length']} chars" if result['success'] else "N/A"
        print(f"{result['level']:<10} {status:<10} {time_str:<15} {length_str:<15}")

    passed = sum(1 for r in results if r['success'])
    print(f"\nTotal: {passed}/{len(results)} reasoning levels working")

    # Observations
    if passed == len(results):
        print("\n✓ All reasoning levels are fully functional!")
        print("\nObservations:")

        # Compare response times
        times = [r['time'] for r in results if r['success']]
        if len(times) > 1:
            if times[2] > times[0]:  # high > low
                print(f"  - 'high' reasoning takes longer ({times[2]:.2f}s vs {times[0]:.2f}s)")
                print(f"    This is expected as it does more thorough reasoning")

        # Compare response lengths
        lengths = [r['length'] for r in results if r['success']]
        if len(lengths) > 1:
            print(f"  - Response lengths vary: {min(lengths)} to {max(lengths)} chars")
            print(f"    Higher reasoning may produce more detailed responses")

        print("\nRecommended usage:")
        print("  - 'low': Quick answers, simple tasks")
        print("  - 'medium': Balanced approach (default)")
        print("  - 'high': Complex problems requiring deep reasoning")

    print("\n" + "="*70)

    return 0 if passed == len(results) else 1

if __name__ == "__main__":
    import sys
    sys.exit(main())
