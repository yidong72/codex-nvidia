# NVIDIA API Provider Setup

This guide shows how to use the NVIDIA NIM API with Codex.

## Quick Start

1. Set your NVIDIA API key as an environment variable:

```bash
export NVIDIA_API_KEY="your-nvidia-api-key-here"
```

2. Add to your `~/.codex/config.toml`:

```toml
# Use NVIDIA provider
model_provider = "nvidia"

# Choose one of the available models:
model = "aws/anthropic/claude-opus-4-5"         # Claude Opus 4.5
# model = "nvidia/openai/gpt-oss-120b"          # GPT-OSS 120B (open source)
# model = "azure/openai/gpt-5.2-codex"          # GPT-5.2 Codex
```

3. Run Codex normally:

```bash
codex
```

## Available Models

The NVIDIA provider supports three models via the NIM API:

### 1. Claude Opus 4.5 (aws/anthropic/claude-opus-4-5)
- Anthropic's most capable model
- Excellent for complex reasoning and coding tasks
- Context window: 128K tokens

### 2. GPT-OSS 120B (nvidia/openai/gpt-oss-120b)
- Open source 120B parameter model
- Good for general coding tasks
- Context window: 128K tokens

### 3. GPT-5.2 Codex (azure/openai/gpt-5.2-codex)
- Specialized for coding tasks
- Uses Responses API (different format)
- Context window: 128K tokens

## Configuration Options

### Basic Configuration

Add the NVIDIA provider to your `~/.codex/config.toml`:

```toml
model_provider = "nvidia"
model = "aws/anthropic/claude-opus-4-5"
```

### Custom Provider Configuration

If you need to customize the NVIDIA provider (e.g., use a different endpoint), add this to `config.toml`:

```toml
[model_providers.nvidia]
name = "NVIDIA"
base_url = "https://inference-api.nvidia.com"
env_key = "NVIDIA_API_KEY"
wire_api = "chat"

model_provider = "nvidia"
model = "aws/anthropic/claude-opus-4-5"
```

### Environment Variable

Make sure to set the API key:

```bash
# In your shell profile (~/.bashrc, ~/.zshrc, etc.)
export NVIDIA_API_KEY="your-api-key-here"
```

Or set it per session:

```bash
NVIDIA_API_KEY="your-key" codex
```

## API Details

The NVIDIA NIM API uses OpenAI-compatible endpoints:

- **Base URL**: `https://inference-api.nvidia.com`
- **API Format**: OpenAI Chat Completions
- **Authentication**: Bearer token via NVIDIA_API_KEY

### Example API Request (for reference)

```python
from openai import OpenAI

client = OpenAI(
    api_key="your-nvidia-api-key",
    base_url="https://inference-api.nvidia.com"
)

response = client.chat.completions.create(
    model="aws/anthropic/claude-opus-4-5",
    messages=[{"role": "user", "content": "Hello!"}],
    temperature=1,
    max_tokens=256
)
```

## Troubleshooting

### API Key Not Found

If you see an error about NVIDIA_API_KEY not being set:

1. Make sure you've exported the environment variable
2. Restart your terminal after adding it to your shell profile
3. Verify it's set: `echo $NVIDIA_API_KEY`

### Model Not Found

Make sure you're using one of the supported model slugs:
- `aws/anthropic/claude-opus-4-5`
- `nvidia/openai/gpt-oss-120b`
- `azure/openai/gpt-5.2-codex`

### Connection Issues

- Verify the NVIDIA API is accessible: `curl https://inference-api.nvidia.com`
- Check your API key is valid
- Ensure you have network connectivity

## Get Your API Key

Get your NVIDIA API key from: https://build.nvidia.com/

## More Information

- NVIDIA NIM Documentation: https://docs.nvidia.com/nim/
- NVIDIA API Catalog: https://build.nvidia.com/
- Codex Configuration: https://developers.openai.com/codex/config-reference
