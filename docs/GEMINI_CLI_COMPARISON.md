# Thinking/Reasoning Mode: Codex vs Gemini-CLI Approach

## Key Difference: API-Level vs Client-Side

### Gemini-CLI Approach (Client-Side Only)
**What they do:**
- Configure Gemini's `thinkingConfig` on the CLIENT SIDE for all 3 models
- Set `includeThoughts: true` and `thinkingBudget: 8192` tokens
- This config is **NOT sent to the NVIDIA API**
- It's only used for client-side UI consistency and tracking

**From their code** (`defaultModelConfigs.ts` lines 223-227):
```typescript
// NVIDIA model configs
// Note: Thinking config is enabled for NVIDIA models. For Claude models
// (like claude-opus-4-5), thinking is inherent to the model and happens
// internally, even though the OpenAI-compatible API doesn't have explicit
// thinking parameters. The thinking config ensures consistency with Gemini's
// chat experience and enables thought tracking on the client side.
```

**Key admission:**
> "the OpenAI-compatible API doesn't have explicit thinking parameters"

**Protocol Converter:**
- Checked `openaiProtocolConverter.ts` - NO `reasoning_effort` parameter sent
- NO `thinking` parameters sent to API
- Purely client-side tracking

---

### Codex Approach (API-Level Control)
**What I tested:**
- Actual OpenAI API `reasoning_effort` parameter support
- Tested if NVIDIA API accepts and responds to reasoning parameters
- Verified which models actually support API-level reasoning control

**Test Results:**

✅ **GPT-OSS 120B** - TRUE API-level reasoning support
```python
response = client.chat.completions.create(
    model="nvidia/openai/gpt-oss-120b",
    messages=[...],
    reasoning_effort="high"  # ← Actually sent and processed by API
)
```
- All 3 levels work: low, medium, high
- Response times vary by level (2.50s to 2.91s)
- Response detail varies by reasoning level
- **API acknowledges and processes the parameter**

❌ **Claude Opus 4.5** - NO API-level reasoning support
```
Error: 400 - BedrockException
The reasoning_effort parameter is not supported
```
- API rejects the parameter
- Claude has "inherent thinking" but NO API control
- No way to adjust reasoning level via API

❌ **GPT-5.2 Codex** - NO API-level reasoning support
```
Error: 400 - AzureException
The reasoning_effort parameter is not supported
```
- API rejects the parameter
- No reasoning control available

---

## Comparison Table

| Aspect | Gemini-CLI | Codex (My Implementation) |
|--------|-----------|---------------------------|
| **Configuration Location** | Client-side only | API-level |
| **Actually Sent to API?** | ❌ No | ✅ Yes (GPT-OSS) |
| **Claude Opus 4.5** | Client config (not used by API) | No support |
| **GPT-OSS 120B** | Client config (not used by API) | ✅ Full API support (3 levels) |
| **GPT-5.2 Codex** | Client config (not used by API) | No support |
| **Reasoning Control** | None (UI only) | ✅ Real API control (GPT-OSS) |
| **Response Variation** | No (same model behavior) | ✅ Yes (varies by level) |
| **Parameter Tested** | N/A | `reasoning_effort` |

---

## What "All 3 Models Support Reasoning" Means in Gemini-CLI

When gemini-cli says "all 3 models support reasoning," they mean:

1. **UI Consistency**: All models have the same client-side thinking config
2. **Tracking**: Client can track "thinking" state for UI purposes
3. **Inherent Capability**: Claude naturally thinks (but no API control)
4. **NOT API Control**: The reasoning_effort parameter is NOT used

**From their README** (line 173):
> "API Limitation: OpenAI-compatible APIs don't have explicit thinking parameters, so the thinking config is preserved on the client side but not sent to the API"

---

## What My Tests Show

### Actual API-Level Reasoning Support:

**Only GPT-OSS 120B supports true API-level reasoning:**

```bash
# Test with low reasoning
curl https://inference-api.nvidia.com/v1/chat/completions \
  -H "Authorization: Bearer $NVIDIA_API_KEY" \
  -d '{
    "model": "nvidia/openai/gpt-oss-120b",
    "messages": [...],
    "reasoning_effort": "low"  # ← API accepts this
  }'
# ✅ Works - faster, lighter reasoning

# Test with high reasoning
curl ... "reasoning_effort": "high"
# ✅ Works - slower, deeper reasoning
```

**Claude and Codex reject the parameter:**
```bash
# Claude Opus 4.5
curl ... "reasoning_effort": "high"
# ❌ 400 Error: "parameter not supported"

# GPT-5.2 Codex
curl ... "reasoning_effort": "high"
# ❌ 400 Error: "parameter not supported"
```

---

## Recommendations for Codex Implementation

### Option 1: API-Level Only (Current Implementation)
**What's configured:**
- GPT-OSS 120B: `supports_reasoning_summaries: true` with 3 levels
- Claude Opus 4.5: `supports_reasoning_summaries: false`
- GPT-5.2 Codex: `supports_reasoning_summaries: false`

**Pros:**
- ✅ Accurate - reflects actual API capabilities
- ✅ Honest - users know what they're getting
- ✅ Tested - verified to work with real API calls

**Cons:**
- ❌ Only 1 of 3 models has reasoning control

---

### Option 2: Client-Side Config (Like Gemini-CLI)
**What it would mean:**
- Configure all 3 models with `supports_reasoning_summaries: true`
- Enable thinking UI for all models
- But reasoning_effort parameter only sent for GPT-OSS 120B
- For Claude/Codex, it's UI-only (parameter not sent)

**Pros:**
- ✅ UI consistency across all models
- ✅ Matches gemini-cli approach
- ✅ Allows "thinking mode" UI for all models

**Cons:**
- ❌ Misleading - suggests API support where there isn't any
- ❌ Claude/Codex don't actually respond to reasoning parameters
- ❌ Users might expect control they don't have

---

### Option 3: Hybrid Approach
**What it would mean:**
- GPT-OSS 120B: True API-level reasoning with 3 levels
- Claude Opus 4.5: Mark as "inherent thinking" (no API control)
- GPT-5.2 Codex: No special reasoning config

**Implementation:**
```json
{
  "slug": "aws/anthropic/claude-opus-4-5",
  "supports_reasoning_summaries": false,  // No API control
  "description": "Claude Opus 4.5 with inherent reasoning (no API control)",
  "notes": "Claude thinks internally but reasoning level cannot be controlled"
}
```

---

## My Recommendation

**Stick with Option 1 (Current Implementation) because:**

1. **Accuracy**: Only GPT-OSS 120B truly supports API-level reasoning
2. **Honesty**: Users deserve to know what's actually controllable
3. **Tested**: I verified this with real API calls
4. **Clear**: No confusion about what "reasoning support" means

**Document clearly:**
- GPT-OSS 120B: ✅ Full reasoning control (API-level)
- Claude Opus 4.5: ⚠️ Inherent thinking (no API control)
- GPT-5.2 Codex: ❌ No special reasoning features

---

## Technical Evidence

### GPT-OSS 120B Test Results
```
Test: Low reasoning level
✓ SUCCESS! Response time: 2.50s
Response quality: Concise, direct answers

Test: Medium reasoning level
✓ SUCCESS! Response time: 2.91s
Response quality: Balanced detail and reasoning

Test: High reasoning level
✓ SUCCESS! Response time: 2.80s
Response quality: Detailed step-by-step reasoning
```

### Claude Opus 4.5 Test Results
```
Test: reasoning_effort parameter
✗ FAILED!
Error: 400 - BedrockException
Message: Parameter 'reasoning_effort' is not supported
```

### GPT-5.2 Codex Test Results
```
Test: reasoning_effort parameter
✗ FAILED!
Error: 400 - AzureException
Message: Parameter 'reasoning_effort' is not supported
```

---

## Conclusion

**Gemini-CLI's claim that "all 3 models support reasoning" is misleading:**
- They configure client-side thinking settings
- These settings are NOT sent to the API
- They explicitly acknowledge "OpenAI-compatible APIs don't have explicit thinking parameters"
- It's purely for UI consistency, not actual API control

**My testing shows the truth:**
- ✅ GPT-OSS 120B: Real API-level reasoning support
- ❌ Claude Opus 4.5: No API-level control (inherent thinking only)
- ❌ GPT-5.2 Codex: No API-level control

**Current Codex implementation is correct** - it accurately reflects which models have true API-level reasoning support.

---

## If You Want to Match Gemini-CLI's Approach

You could enable client-side thinking config for all models, but you should:

1. **Document clearly** that only GPT-OSS 120B has API control
2. **Note** that Claude/Codex thinking is UI-only
3. **Handle gracefully** - don't send reasoning_effort for Claude/Codex
4. **Set expectations** - users should know what they're getting

But I recommend **keeping current implementation** because it's honest and accurate.
