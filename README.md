# Open-Model VRAM Calculator & Live Cloud GPU CLI

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24800369.svg)](https://doi.org/10.5281/zenodo.24800369)

Zero-dependency Python 3 CLI and live Markdown SVG badges to size VRAM requirements for any open-weight Hugging Face model and match it against live, verified in-stock cloud GPU prices across 45+ clouds (H100, H200, B200, A100, L40S, MI300X, RTX 5090, RTX 4090).

Powered by the free, keyless [FastGPU API](https://fastgpu.co/docs), the daily-updated [Open Model VRAM Requirements Dataset (CC BY 4.0)](https://huggingface.co/datasets/fastgpu/open-model-vram-requirements), and the citable [Zenodo archive](https://zenodo.org/records/24800369).

## Live Open-Model VRAM & Price Badges (LLMs, Image, Video & ComfyUI)

Click any badge to open the full precision breakdown (BF16/FP16, FP8/INT8, INT4/Q4), zero-OOM sizing, and verified in-stock cloud GPU prices:

### Open-Weight LLMs

| Model | Live VRAM & Cheapest Cloud GPU | Dedicated GPU Guide |
| --- | --- | --- |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | [![NemoChonk-Nano-95B VRAM](https://fastgpu.co/badge/model/mistralai/NemoChonk-Nano-95B-A7B-Preview.svg)](https://fastgpu.co/vram-calculator/mistralai/NemoChonk-Nano-95B-A7B-Preview?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for NemoChonk Nano 95B](https://fastgpu.co/best-gpu-for/nemochonk-nano-95b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `zai-org/GLM-5.4` | [![GLM-5.4 VRAM](https://fastgpu.co/badge/model/zai-org/GLM-5.4.svg)](https://fastgpu.co/vram-calculator/zai-org/GLM-5.4?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for GLM-5.4](https://fastgpu.co/best-gpu-for/glm-5-4?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `moonshotai/Kimi-K3.1-Pro` | [![Kimi-K3.1-Pro VRAM](https://fastgpu.co/badge/model/moonshotai/Kimi-K3.1-Pro.svg)](https://fastgpu.co/vram-calculator/moonshotai/Kimi-K3.1-Pro?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Kimi K3.1 Pro](https://fastgpu.co/best-gpu-for/kimi-k3-1-pro?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | [![Nemotron Cascade 3 30B VRAM](https://fastgpu.co/badge/model/nvidia/Nemotron-Labs-Cascade-3-30B-A3B.svg)](https://fastgpu.co/vram-calculator/nvidia/Nemotron-Labs-Cascade-3-30B-A3B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Nemotron Cascade 3 30B](https://fastgpu.co/best-gpu-for/nemotron-cascade-3-30b-a3b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `Cloudflare/clef-2` | [![Clef-2 VRAM](https://fastgpu.co/badge/model/Cloudflare/clef-2.svg)](https://fastgpu.co/vram-calculator/Cloudflare/clef-2?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Cloudflare Clef-2](https://fastgpu.co/best-gpu-for/clef-2?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `meta-models/Muse-Glimmer-1.5-30B` | [![Muse-Glimmer-1.5-30B VRAM](https://fastgpu.co/badge/model/meta-models/Muse-Glimmer-1.5-30B.svg)](https://fastgpu.co/vram-calculator/meta-models/Muse-Glimmer-1.5-30B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Muse Glimmer 1.5 30B](https://fastgpu.co/best-gpu-for/muse-glimmer-1-5-30b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `google/gemma-4-31b-it` | [![Gemma-4-31B VRAM](https://fastgpu.co/badge/model/google/gemma-4-31b-it.svg)](https://fastgpu.co/vram-calculator/google/gemma-4-31b-it?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Gemma 4 31B](https://fastgpu.co/best-gpu-for/gemma-4-31b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `google/gemma-4-26b-a4b-it` | [![Gemma-4-26B-A4B VRAM](https://fastgpu.co/badge/model/google/gemma-4-26b-a4b-it.svg)](https://fastgpu.co/vram-calculator/google/gemma-4-26b-a4b-it?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Gemma 4 26B A4B](https://fastgpu.co/best-gpu-for/gemma-4-26b-a4b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `Qwen/Qwen4-35B-A3B` | [![Qwen4-35B-A3B VRAM](https://fastgpu.co/badge/model/Qwen/Qwen4-35B-A3B.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen4-35B-A3B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Qwen4-35B-A3B](https://fastgpu.co/best-gpu-for/qwen4-35b-a3b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `Qwen/Qwen3.8-27B` | [![Qwen3.8-27B VRAM](https://fastgpu.co/badge/model/Qwen/Qwen3.8-27B.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen3.8-27B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Qwen3.8 27B](https://fastgpu.co/best-gpu-for/qwen3-8-27b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `Qwen/Qwen3.8-Flash-Next` | [![Qwen3.8-Flash-Next VRAM](https://fastgpu.co/badge/model/Qwen/Qwen3.8-Flash-Next.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen3.8-Flash-Next?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Qwen3.8 Flash Next](https://fastgpu.co/best-gpu-for/qwen3-8-flash-next?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `Qwen/Qwen3-32B` | [![Qwen3-32B VRAM](https://fastgpu.co/badge/model/Qwen/Qwen3-32B.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen3-32B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Qwen3 32B](https://fastgpu.co/best-gpu-for/qwen3-32b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `deepseek-ai/DeepSeek-R1-Distill-Llama-70B` | [![DeepSeek-R1-70B VRAM](https://fastgpu.co/badge/model/deepseek-ai/DeepSeek-R1-Distill-Llama-70B.svg)](https://fastgpu.co/vram-calculator/deepseek-ai/DeepSeek-R1-Distill-Llama-70B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for DeepSeek-R1 70B](https://fastgpu.co/best-gpu-for/deepseek-r1-70b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `meta-llama/Llama-3.3-70B-Instruct` | [![Llama-3.3-70B VRAM](https://fastgpu.co/badge/model/meta-llama/Llama-3.3-70B-Instruct.svg)](https://fastgpu.co/vram-calculator/meta-llama/Llama-3.3-70B-Instruct?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Llama 3 70B](https://fastgpu.co/best-gpu-for/llama-3-70b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `deepseek-ai/DeepSeek-R1` | [![DeepSeek-R1 VRAM](https://fastgpu.co/badge/model/deepseek-ai/DeepSeek-R1.svg)](https://fastgpu.co/vram-calculator/deepseek-ai/DeepSeek-R1?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for DeepSeek R1](https://fastgpu.co/best-gpu-for/deepseek-r1?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | [![DeepSeek-V4.1-Flash-1214 VRAM](https://fastgpu.co/badge/model/deepseek-ai/DeepSeek-V4.1-Flash-1214.svg)](https://fastgpu.co/vram-calculator/deepseek-ai/DeepSeek-V4.1-Flash-1214?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for DeepSeek V4.1 Flash](https://fastgpu.co/best-gpu-for/deepseek-v4-1-flash?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `openai/gpt-oss-120b` | [![gpt-oss-120b VRAM](https://fastgpu.co/badge/model/openai/gpt-oss-120b.svg)](https://fastgpu.co/vram-calculator/openai/gpt-oss-120b?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for gpt-oss-120b](https://fastgpu.co/best-gpu-for/gpt-oss-120b?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |

### Open-Weight Image, Video & ComfyUI Models

| Model | Live VRAM & Cheapest Cloud GPU | Dedicated GPU Guide |
| --- | --- | --- |
| `black-forest-labs/FLUX.1-dev` | [![FLUX.1-dev VRAM](https://fastgpu.co/badge/model/black-forest-labs/FLUX.1-dev.svg)](https://fastgpu.co/vram-calculator/black-forest-labs/FLUX.1-dev?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Flux](https://fastgpu.co/best-gpu-for/flux?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) · [ComfyUI](https://fastgpu.co/best-gpu-for/comfyui?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `black-forest-labs/FLUX.2-dev` | [![FLUX.2-dev VRAM](https://fastgpu.co/badge/model/black-forest-labs/FLUX.2-dev.svg)](https://fastgpu.co/vram-calculator/black-forest-labs/FLUX.2-dev?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for FLUX.2 Dev](https://fastgpu.co/best-gpu-for/flux-2?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `Wan-AI/Wan2.2-T2V-A14B` | [![Wan2.2-T2V-A14B VRAM](https://fastgpu.co/badge/model/Wan-AI/Wan2.2-T2V-A14B.svg)](https://fastgpu.co/vram-calculator/Wan-AI/Wan2.2-T2V-A14B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for Wan 2.2](https://fastgpu.co/best-gpu-for/wan-2-2?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `tencent/HunyuanVideo-1.5` | [![HunyuanVideo-1.5 VRAM](https://fastgpu.co/badge/model/tencent/HunyuanVideo-1.5.svg)](https://fastgpu.co/vram-calculator/tencent/HunyuanVideo-1.5?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for HunyuanVideo](https://fastgpu.co/best-gpu-for/hunyuan-video?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `Lightricks/LTX-2` | [![LTX-2 VRAM](https://fastgpu.co/badge/model/Lightricks/LTX-2.svg)](https://fastgpu.co/vram-calculator/Lightricks/LTX-2?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [Best GPU for LTX-2 / LTX-Video](https://fastgpu.co/best-gpu-for/ltx-video?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |
| `Qwen/Qwen-Image` | [![Qwen-Image VRAM](https://fastgpu.co/badge/model/Qwen/Qwen-Image.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen-Image?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) | [AI Image Cost per GPU](https://fastgpu.co/ai-image-cost?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) |

### Embed a live badge in any model card or README

Replace `<org>/<repo>` with any public Hugging Face model ID (no API key or build step required):

```markdown
[![VRAM & GPU Price](https://fastgpu.co/badge/model/mistralai/NemoChonk-Nano-95B-A7B-Preview.svg)](https://fastgpu.co/vram-calculator/mistralai/NemoChonk-Nano-95B-A7B-Preview)
```

## Quick Start (Zero Dependencies)

Requires only Python 3.10+ standard library (no `pip install` needed):

```bash
# Size FLUX.1-dev, Wan 2.2, HunyuanVideo 1.5 or LTX-2 and show verified in-stock GPUs
python3 vram_match.py Wan-AI/Wan2.2-T2V-A14B --rent-now --signup-credit
python3 vram_match.py tencent/HunyuanVideo-1.5 --rent-now
python3 vram_match.py black-forest-labs/FLUX.1-dev --precision fp8 --rent-now

# Size DeepSeek-R1 70B or Llama 3.3 70B at 4-bit with a $1.50/hr budget
python3 vram_match.py deepseek-ai/DeepSeek-R1-Distill-Llama-70B --precision q4 --budget 1.50 --rent-now

# Price DeepSeek-V4.1-Flash with Engram tables offloaded to host CPU RAM (cuts GPU VRAM ~40%)
python3 vram_match.py deepseek-ai/DeepSeek-V4.1-Flash-1214 --precision int4 --engram-placement host

# Match raw VRAM requirement (e.g. 48 GB) with JSON output
python3 vram_match.py --vram 48 --budget 1.00 --rent-now --json
```

## Use Inside AI Coding Assistants (Zero Auth)

FastGPU also exposes a free remote MCP server (`https://fastgpu.co/api/mcp`, Official MCP Registry `co.fastgpu/fastgpu` v1.6.0) with `list_gpu_prices`, `match_workload`, `estimate_finetune_cost` (backed by real measured 8-GPU speeds), `plan_gpu_job`, `price_gpu_cluster`, and `check_gpu_quote`:

- **Claude Code:** `/plugin install fastgpu --marketplace founden-bot/fastgpu-claude-plugin`
- **Gemini CLI:** `gemini extensions install https://github.com/founden-bot/fastgpu-gemini`
- **Cursor / Cline / Windsurf / Claude Desktop:**
  ```json
  {
    "mcpServers": {
      "fastgpu": { "url": "https://fastgpu.co/api/mcp" }
    }
  }
  ```

## Related Open Resources

- **Q1 2027 Live Cloud GPU Pricing & Hyperscaler Exit**: [fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) · [Hyperscaler vs GPU Cloud Savings Space](https://huggingface.co/spaces/fastgpu/hyperscaler-vs-gpu-cloud-calculator) · [Startup GPU Credits](https://fastgpu.co/free-gpu-credits/startups?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli)
- **GPU Job Cost, Runtime & Spot Planner**: [fastgpu.co/gpu-job-cost-calculator](https://fastgpu.co/gpu-job-cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) · [Measured 8-GPU Fine-Tuning Benchmarks (CC BY 4.0)](https://huggingface.co/datasets/fastgpu/llm-finetune-gpu-benchmarks)
- **Interactive VRAM & Cost Calculators**: [fastgpu.co/vram-calculator](https://fastgpu.co/vram-calculator?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) · [Fine-Tuning Cost Calculator](https://fastgpu.co/fine-tuning-cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) · [LLM Training & Inference Cost Calculator](https://fastgpu.co/tools/llm-training-inference-cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli)
- **Measured vLLM Tokens per Second per GPU (CC BY 4.0, daily live $/1M tokens)**: [fastgpu.co/llm-tokens-per-second](https://fastgpu.co/llm-tokens-per-second?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) · [huggingface.co/datasets/fastgpu/llm-serving-gpu-benchmarks](https://huggingface.co/datasets/fastgpu/llm-serving-gpu-benchmarks) · [LLM Tokens/sec Space](https://huggingface.co/spaces/fastgpu/llm-tokens-per-second-by-gpu)
- **Open Model VRAM Requirements Dataset (CC BY 4.0, daily refresh)**: [huggingface.co/datasets/fastgpu/open-model-vram-requirements](https://huggingface.co/datasets/fastgpu/open-model-vram-requirements)
- **Live Cloud GPU Prices Dataset (CC BY 4.0, daily refresh)**: [huggingface.co/datasets/fastgpu/cloud-gpu-prices](https://huggingface.co/datasets/fastgpu/cloud-gpu-prices)
- **Interactive Hugging Face Spaces**:
  - [VRAM & GPU Cost Calculator](https://huggingface.co/spaces/fastgpu/vram-and-gpu-cost-calculator)
  - [LLM Inference Cost Calculator](https://huggingface.co/spaces/fastgpu/llm-inference-cost-calculator)
  - [Fine-Tuning Cost Calculator](https://huggingface.co/spaces/fastgpu/fine-tuning-cost-calculator)
  - [What Can My GPU Run?](https://huggingface.co/spaces/fastgpu/what-can-my-gpu-run)
- **Public REST API & OpenAPI Docs**: [fastgpu.co/docs](https://fastgpu.co/docs)

*Some of the links are from our partners. We might earn a commission if you click one.*

## License

MIT
