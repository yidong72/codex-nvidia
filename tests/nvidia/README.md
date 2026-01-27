# NVIDIA API Integration Tests

Comprehensive test suite for NVIDIA Inference API integration with Codex.

## Prerequisites

```bash
pip install openai  # OpenAI Python SDK
export NVIDIA_API_KEY="your-key-here"
```

## Test Files

### Core Functionality Tests

**`test_nvidia_models.py`**
- Tests all 3 NVIDIA models with basic prompts
- Verifies non-streaming functionality
- Confirms API authentication
- **Run**: `python3 test_nvidia_models.py`

**`test_streaming.py`**
- Tests streaming functionality for Claude and GPT-OSS
- Verifies chunk-by-chunk response delivery
- **Run**: `python3 test_streaming.py`

### Thinking/Reasoning Tests

**`test_claude_extended_thinking.py`**
- Tests Claude Opus 4.5 Extended Thinking mode
- Verifies thinking budget parameter (31,999 tokens)
- Checks for reasoning_content and thinking_blocks in response
- **Run**: `python3 test_claude_extended_thinking.py`

**`test_reasoning_levels.py`**
- Tests GPT-OSS 120B with all 3 reasoning levels (low/medium/high)
- Measures response times and quality by level
- Verifies reasoning_effort parameter
- **Run**: `python3 test_reasoning_levels.py`

**`test_codex_final.py`**
- Tests GPT-5.2 Codex with Responses API
- Verifies built-in reasoning (output[0] = reasoning, output[1] = message)
- Checks response structure
- **Run**: `python3 test_codex_final.py`

**`test_thinking_mode.py`**
- Comprehensive thinking mode detection across all models
- Tests both reasoning_effort and extended thinking parameters
- **Run**: `python3 test_thinking_mode.py`

### Additional Tests

**`test_codex_thinking.py`**
- Early test for GPT-5.2 Codex thinking support
- Uses Chat Completions API (incorrect for this model)
- **Note**: Use `test_codex_final.py` instead

**`test_codex_responses_api.py`**
- Detailed Responses API testing for GPT-5.2 Codex
- Tests different parameter configurations
- **Run**: `python3 test_codex_responses_api.py`

## Running All Tests

```bash
# Run all core tests
for test in test_nvidia_models.py test_streaming.py test_claude_extended_thinking.py test_reasoning_levels.py test_codex_final.py; do
    echo "Running $test..."
    python3 "$test"
    echo ""
done
```

## Test Results Summary

All tests passed successfully:

```
✓ test_nvidia_models.py - 3/3 models working
✓ test_streaming.py - 2/2 models streaming
✓ test_claude_extended_thinking.py - Extended thinking verified
✓ test_reasoning_levels.py - All 3 levels working
✓ test_codex_final.py - Responses API with reasoning confirmed
```

## What Each Test Verifies

### Claude Opus 4.5
- ✅ Extended Thinking with 31,999 token budget
- ✅ Thinking content in response
- ✅ Temperature = 1 requirement
- ✅ Step-by-step reasoning visible

### GPT-OSS 120B
- ✅ Reasoning Effort parameter (low/medium/high)
- ✅ Response time varies by level (2.5s - 2.9s)
- ✅ Response quality varies by level
- ✅ Streaming support

### GPT-5.2 Codex
- ✅ Responses API (not Chat Completions)
- ✅ Built-in reasoning always enabled
- ✅ output[0].type == "reasoning"
- ✅ output[1].type == "message"
- ✅ reasoning.effort = "medium" in response

## Common Issues

### ModuleNotFoundError: No module named 'openai'
```bash
pip install openai
```

### API Key Not Set
```bash
export NVIDIA_API_KEY="sk-..."
```

### Connection Timeout
- Check internet connectivity
- Verify firewall allows https://inference-api.nvidia.com

### Model Access Denied
- Verify API key is valid
- Check account has access to specific model

## Test Output Examples

### Successful Test
```
======================================================================
Testing: Claude Opus 4.5
Model: aws/anthropic/claude-opus-4-5
Base URL: https://inference-api.nvidia.com
======================================================================
✓ SUCCESS!
Response time: 3.45s
Response: Here's a Python function to add two numbers...
```

### Failed Test
```
✗ FAILED!
Error: 400 - API key invalid
```

## Writing New Tests

Template for new tests:

```python
from openai import OpenAI

API_KEY = "your-nvidia-api-key-here"
BASE_URL = "https://inference-api.nvidia.com"

def test_something():
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    response = client.chat.completions.create(
        model="aws/anthropic/claude-opus-4-5",
        messages=[{"role": "user", "content": "Test prompt"}],
        max_tokens=100
    )

    assert response.choices[0].message.content
    print("✓ Test passed!")

if __name__ == "__main__":
    test_something()
```

## Contributing

When adding new tests:
1. Follow the naming convention: `test_*.py`
2. Include clear docstrings
3. Add error handling
4. Print clear success/failure messages
5. Update this README

## License

Apache 2.0 (same as Codex project)
