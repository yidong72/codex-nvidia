# Quick Start: NVIDIA API Provider

## What Was Added

### 1. NVIDIA Provider (Rust code)
- Added `create_nvidia_provider()` function in `codex-rs/core/src/model_provider_info.rs:264`
- Registered NVIDIA provider in `built_in_model_providers()` at line 316
- Added test case at line 513

### 2. Three New Models (models.json)
Added to `codex-rs/core/models.json`:
- `aws/anthropic/claude-opus-4-5` - Claude Opus 4.5
- `nvidia/openai/gpt-oss-120b` - GPT-OSS 120B (open source)
- `azure/openai/gpt-5.2-codex` - GPT-5.2 Codex

## How to Use

### Step 1: Set API Key
```bash
export NVIDIA_API_KEY="your-nvidia-api-key-here"
```

### Step 2: Configure Codex
Edit `~/.codex/config.toml`:

```toml
model_provider = "nvidia"
model = "aws/anthropic/claude-opus-4-5"
```

### Step 3: Build and Run
```bash
# Build the project (adjust based on your build system)
cd codex-rs
cargo build --release

# Or use your existing build process
```

### Step 4: Select Models
You can switch between models by changing the `model` setting:

```toml
# Claude Opus 4.5 (recommended for complex tasks)
model = "aws/anthropic/claude-opus-4-5"

# GPT-OSS 120B (open source model)
model = "nvidia/openai/gpt-oss-120b"

# GPT-5.2 Codex (specialized for coding)
model = "azure/openai/gpt-5.2-codex"
```

## Files Modified

1. `codex-rs/core/src/model_provider_info.rs`
   - Added `NVIDIA_PROVIDER_ID` constant
   - Added `create_nvidia_provider()` function
   - Registered provider in `built_in_model_providers()`
   - Added test case

2. `codex-rs/core/models.json`
   - Added 3 new model definitions for NVIDIA models

## Configuration Reference

See `nvidia-config-example.toml` for a complete configuration example.
See `NVIDIA_SETUP.md` for detailed setup instructions.

## API Details

- **Base URL**: https://inference-api.nvidia.com
- **Authentication**: Bearer token (NVIDIA_API_KEY)
- **Wire API**: Chat Completions (OpenAI-compatible)
- **Models Available**: 3 (Claude Opus, GPT-OSS, GPT-Codex)

## Next Steps

1. Build the Codex project
2. Set the NVIDIA_API_KEY environment variable
3. Update your config.toml
4. Run Codex and select your preferred model
5. Start coding!
