# Open-Model VRAM Calculator & Live Cloud GPU CLI

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24800369.svg)](https://doi.org/10.5281/zenodo.24800369)

Zero-dependency Python 3 CLI and live Markdown SVG badges to size VRAM requirements for any open-weight Hugging Face model and match it against live, verified in-stock cloud GPU prices.

Powered by the free, keyless [FastGPU API](https://fastgpu.co/docs), the daily-updated [Open Model VRAM Requirements Dataset (CC BY 4.0)](https://huggingface.co/datasets/fastgpu/open-model-vram-requirements), and the citable [Zenodo archive](https://zenodo.org/records/24800369).

## Live Open-Model VRAM & Price Badges

Click any badge to open the full precision breakdown, KV-cache sizing, and verified in-stock cloud GPU prices:

| Model | Live VRAM & Cheapest Cloud GPU |
| --- | --- |
| `Qwen/Qwen4-35B-A3B` | [![Qwen4-35B-A3B VRAM](https://fastgpu.co/badge/model/Qwen/Qwen4-35B-A3B.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen4-35B-A3B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `Qwen/Qwen3.8-27B` | [![Qwen3.8-27B VRAM](https://fastgpu.co/badge/model/Qwen/Qwen3.8-27B.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen3.8-27B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `deepseek-ai/DeepSeek-V3` | [![DeepSeek-V3 VRAM](https://fastgpu.co/badge/model/deepseek-ai/DeepSeek-V3.svg)](https://fastgpu.co/vram-calculator/deepseek-ai/DeepSeek-V3?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `deepseek-ai/DeepSeek-R1` | [![DeepSeek-R1 VRAM](https://fastgpu.co/badge/model/deepseek-ai/DeepSeek-R1.svg)](https://fastgpu.co/vram-calculator/deepseek-ai/DeepSeek-R1?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `thinkingmachines/Inkling-2-Mini` | [![Inkling-2-Mini VRAM](https://fastgpu.co/badge/model/thinkingmachines/Inkling-2-Mini.svg)](https://fastgpu.co/vram-calculator/thinkingmachines/Inkling-2-Mini?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `Amazon-FMR/Ergo` | [![Amazon-FMR Ergo VRAM](https://fastgpu.co/badge/model/Amazon-FMR/Ergo.svg)](https://fastgpu.co/vram-calculator/Amazon-FMR/Ergo?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `meta-llama/Llama-3.3-70B-Instruct` | [![Llama-3.3-70B VRAM](https://fastgpu.co/badge/model/meta-llama/Llama-3.3-70B-Instruct.svg)](https://fastgpu.co/vram-calculator/meta-llama/Llama-3.3-70B-Instruct?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `Qwen/Qwen2.5-Coder-32B-Instruct` | [![Qwen2.5-Coder-32B VRAM](https://fastgpu.co/badge/model/Qwen/Qwen2.5-Coder-32B-Instruct.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen2.5-Coder-32B-Instruct?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `openai/gpt-oss-120b` | [![gpt-oss-120b VRAM](https://fastgpu.co/badge/model/openai/gpt-oss-120b.svg)](https://fastgpu.co/vram-calculator/openai/gpt-oss-120b?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |

### Embed a live badge in any model card or README

Replace `<org>/<repo>` with any public Hugging Face model ID (no API key or build step required):

```markdown
[![VRAM & GPU Price](https://fastgpu.co/badge/model/Qwen/Qwen3.8-27B.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen3.8-27B)
```

## Quick Start (Zero Dependencies)

Requires only Python 3.10+ standard library (no `pip install` needed):

```bash
# Size any Hugging Face model and show verified in-stock GPUs
python3 vram_match.py Qwen/Qwen3.8-27B --rent-now

# Size at Q4 with a $1.50/hr budget
python3 vram_match.py deepseek-ai/DeepSeek-R1 --precision q4 --budget 1.50 --rent-now

# Match raw VRAM requirement (e.g. 48 GB) with JSON output
python3 vram_match.py --vram 48 --budget 1.50 --rent-now --json
```

## Related Open Resources

- **Interactive VRAM Calculator**: [fastgpu.co/vram-calculator](https://fastgpu.co/vram-calculator?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli)
- **Open Model VRAM Requirements Dataset (CC BY 4.0, daily refresh)**: [huggingface.co/datasets/fastgpu/open-model-vram-requirements](https://huggingface.co/datasets/fastgpu/open-model-vram-requirements)
- **Live Cloud GPU Prices Dataset (CC BY 4.0, daily refresh)**: [huggingface.co/datasets/fastgpu/cloud-gpu-prices](https://huggingface.co/datasets/fastgpu/cloud-gpu-prices)
- **Interactive Hugging Face Spaces**:
  - [VRAM & GPU Cost Calculator](https://huggingface.co/spaces/fastgpu/vram-and-gpu-cost-calculator)
  - [LLM Inference Cost Calculator](https://huggingface.co/spaces/fastgpu/llm-inference-cost-calculator)
  - [Fine-Tuning Cost Calculator](https://huggingface.co/spaces/fastgpu/fine-tuning-cost-calculator)
  - [What Can My GPU Run?](https://huggingface.co/spaces/fastgpu/what-can-my-gpu-run)
- **Public REST API & OpenAPI Docs**: [fastgpu.co/docs](https://fastgpu.co/docs)

## License

MIT

## Free New-Account Cloud GPU Credits

Before paying out of pocket to benchmark a model:

- **Vultr:** [$300 free credit for 30 days](https://fastgpu.co/free-gpu-credits/vultr?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) (125+ hours on a 1x A100 80GB at current rates)
- **RunPod:** [New-account referral bonus](https://fastgpu.co/free-gpu-credits/runpod?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) on first deposit

*Disclosure: FastGPU earns a referral commission on qualifying partner signups.*

## Live GPU Cloud Price Index & Market Data

- **Canonical Live GPU Cloud Price Index:** [fastgpu.co/price-index](https://fastgpu.co/price-index) (30-day Spot, On-Demand, Reserved, and Hyperscaler benchmarks for H100 SXM, H200, B200, A100 80GB, and RTX 4090)
- **Downloadable 30-Day Sample (Keyless):** [CSV](https://fastgpu.co/api/for-providers/sample?format=csv&download=1) · [JSON](https://fastgpu.co/api/for-providers/sample?format=json&download=1)
- **Market Data for GPU Clouds & AI-Infra Teams:** [fastgpu.co/for-providers](https://fastgpu.co/for-providers)
- **Zero-Auth Remote MCP Server:** `https://fastgpu.co/api/mcp`
