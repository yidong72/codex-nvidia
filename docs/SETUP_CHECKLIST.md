# NVIDIA API Setup Checklist

## ✅ Completed Steps

### 1. Code Integration ✓
- [x] Added NVIDIA provider to `codex-rs/core/src/model_provider_info.rs`
- [x] Added 3 models to `codex-rs/core/models.json`
- [x] Added test cases
- [x] Validated JSON syntax

### 2. API Testing ✓
- [x] Tested Claude Opus 4.5 - **WORKING**
- [x] Tested GPT-OSS 120B - **WORKING**
- [x] Tested GPT-5.2 Codex - **WORKING**
- [x] Tested streaming - **WORKING**
- [x] Verified API authentication - **WORKING**

## 📋 Your Next Steps

### Step 1: Build the Project
```bash
cd /home/yidong/Projects/codex/codex-rs

# If using Cargo:
cargo build --release

# Or use your existing build system (bazel, etc.)
```

### Step 2: Set Environment Variable
Add to your shell profile (`~/.bashrc` or `~/.zshrc`):
```bash
export NVIDIA_API_KEY="your-nvidia-api-key-here"
```

Then reload:
```bash
source ~/.bashrc  # or source ~/.zshrc
```

Or set for current session:
```bash
export NVIDIA_API_KEY="your-nvidia-api-key-here"
```

### Step 3: Configure Codex
Edit `~/.codex/config.toml`:

**Option A - Use Claude Opus 4.5 (Recommended)**
```toml
model_provider = "nvidia"
model = "aws/anthropic/claude-opus-4-5"
```

**Option B - Use GPT-OSS 120B**
```toml
model_provider = "nvidia"
model = "nvidia/openai/gpt-oss-120b"
```

**Option C - Use GPT-5.2 Codex**
```toml
model_provider = "nvidia"
model = "azure/openai/gpt-5.2-codex"
```

### Step 4: Run Codex
```bash
codex
```

### Step 5: Switch Models Anytime
You can change models by editing `~/.codex/config.toml` and updating the `model` line.

## 🎯 Quick Model Selection Guide

| Model | Best For | Speed | Quality |
|-------|----------|-------|---------|
| `aws/anthropic/claude-opus-4-5` | Complex tasks, comprehensive explanations | Fast | Excellent |
| `azure/openai/gpt-5.2-codex` | Code generation, refactoring | Good | Very Good |
| `nvidia/openai/gpt-oss-120b` | General purpose, open source | Fast | Good |

## 📊 Test Results Summary

```
✓ PASS: Claude Opus 4.5 (aws/anthropic/claude-opus-4-5)
✓ PASS: GPT-OSS 120B (nvidia/openai/gpt-oss-120b)
✓ PASS: GPT-5.2 Codex (azure/openai/gpt-5.2-codex)

Total: 3/3 passed
Streaming: Verified working
```

## 📁 Reference Files Created

All documentation is in the scratchpad directory:
- `TEST_REPORT.md` - Complete test results
- `NVIDIA_SETUP.md` - Detailed setup guide
- `nvidia-config-example.toml` - Example config
- `QUICK_START.md` - Quick reference
- `test_nvidia_models.py` - Test script
- `test_streaming.py` - Streaming test

## 🔧 Troubleshooting

### If you see "NVIDIA_API_KEY not found"
```bash
echo $NVIDIA_API_KEY  # Should show your key
```

### If build fails
Check that you're in the correct directory and have Rust/Cargo installed.

### If model doesn't work
1. Verify API key is set
2. Check internet connection
3. Verify model slug is correct

## ✨ You're Ready!

After completing steps 1-4 above, you'll be able to use all three NVIDIA models in Codex. Simply change the `model` setting in your config file to switch between them.
