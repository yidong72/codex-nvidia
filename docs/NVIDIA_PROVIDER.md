# NVIDIA API Provider

Codex now includes built-in support for NVIDIA Inference API with three models featuring advanced thinking/reasoning capabilities.

## Quick Start

```bash
# Set API key
export NVIDIA_API_KEY="your-key-here"

# Configure in ~/.codex/config.toml
model_provider = "nvidia"
model = "aws/anthropic/claude-opus-4-5"

# Run Codex
codex
```

## Available Models

### 1. Claude Opus 4.5 (Recommended)
- **Slug**: `aws/anthropic/claude-opus-4-5`
- **Thinking**: Extended Thinking (31,999 token budget)
- **Best for**: Complex reasoning, architecture decisions, debugging

### 2. GPT-OSS 120B
- **Slug**: `nvidia/openai/gpt-oss-120b`
- **Thinking**: Reasoning Effort (low/medium/high)
- **Best for**: General coding, open-source alternative

### 3. GPT-5.2 Codex
- **Slug**: `azure/openai/gpt-5.2-codex`
- **Thinking**: Built-in reasoning (always on)
- **Best for**: Code generation, refactoring

## Configuration

```toml
# In ~/.codex/config.toml
model_provider = "nvidia"
model = "aws/anthropic/claude-opus-4-5"
```

## Get API Key

Visit https://build.nvidia.com/ to create an account and generate your API key.

## Full Documentation

See [NVIDIA_INTEGRATION.md](../NVIDIA_INTEGRATION.md) for complete documentation including:
- Detailed model specifications
- Thinking/reasoning mechanisms
- API usage examples
- Testing instructions
- Troubleshooting guide
