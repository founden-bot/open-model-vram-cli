# Open-Model VRAM Calculator & Live Cloud GPU CLI

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24800369.svg)](https://doi.org/10.5281/zenodo.24800369)

Zero-dependency Python 3 CLI and live Markdown SVG badges to size VRAM requirements for any open-weight Hugging Face model and match it against live, verified in-stock cloud GPU prices across 45+ clouds (H100, H200, B200, A100, L40S, MI300X, RTX 5090, RTX 4090).

Powered by the free, keyless [FastGPU API](https://fastgpu.co/docs), the daily-updated [Open Model VRAM Requirements Dataset (CC BY 4.0)](https://huggingface.co/datasets/fastgpu/open-model-vram-requirements), and the citable [Zenodo archive](https://zenodo.org/records/24800369).

## Live Open-Model VRAM & Price Badges (Q1 2027)

Click any badge to open the full precision breakdown, KV-cache sizing, and verified in-stock cloud GPU prices:

| Model | Live VRAM & Cheapest Cloud GPU |
| --- | --- |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | [![DeepSeek-V4.1-Flash-1214 VRAM](https://fastgpu.co/badge/model/deepseek-ai/DeepSeek-V4.1-Flash-1214.svg)](https://fastgpu.co/vram-calculator/deepseek-ai/DeepSeek-V4.1-Flash-1214?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | [![NemoChonk-Nano-95B VRAM](https://fastgpu.co/badge/model/mistralai/NemoChonk-Nano-95B-A7B-Preview.svg)](https://fastgpu.co/vram-calculator/mistralai/NemoChonk-Nano-95B-A7B-Preview?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | [![NemoChonk-Flash-422B VRAM](https://fastgpu.co/badge/model/mistralai/NemoChonk-Flash-422B-A24B-Preview.svg)](https://fastgpu.co/vram-calculator/mistralai/NemoChonk-Flash-422B-A24B-Preview?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `Qwen/Qwen4-35B-A3B` | [![Qwen4-35B-A3B VRAM](https://fastgpu.co/badge/model/Qwen/Qwen4-35B-A3B.svg)](https://fastgpu.co/vram-calculator/Qwen/Qwen4-35B-A3B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `meta-models/Muse-Glimmer-1.5-30B` | [![Muse-Glimmer-1.5-30B VRAM](https://fastgpu.co/badge/model/meta-models/Muse-Glimmer-1.5-30B.svg)](https://fastgpu.co/vram-calculator/meta-models/Muse-Glimmer-1.5-30B?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `meta-llama/Llama-3.3-70B-Instruct` | [![Llama-3.3-70B VRAM](https://fastgpu.co/badge/model/meta-llama/Llama-3.3-70B-Instruct.svg)](https://fastgpu.co/vram-calculator/meta-llama/Llama-3.3-70B-Instruct?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `deepseek-ai/DeepSeek-R1` | [![DeepSeek-R1 VRAM](https://fastgpu.co/badge/model/deepseek-ai/DeepSeek-R1.svg)](https://fastgpu.co/vram-calculator/deepseek-ai/DeepSeek-R1?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |
| `openai/gpt-oss-120b` | [![gpt-oss-120b VRAM](https://fastgpu.co/badge/model/openai/gpt-oss-120b.svg)](https://fastgpu.co/vram-calculator/openai/gpt-oss-120b?utm_source=github&utm_medium=badge&utm_campaign=open-model-vram-cli) |

### Embed a live badge in any model card or README

Replace `<org>/<repo>` with any public Hugging Face model ID (no API key or build step required):

```markdown
[![VRAM & GPU Price](https://fastgpu.co/badge/model/mistralai/NemoChonk-Nano-95B-A7B-Preview.svg)](https://fastgpu.co/vram-calculator/mistralai/NemoChonk-Nano-95B-A7B-Preview)
```

## Quick Start (Zero Dependencies)

Requires only Python 3.10+ standard library (no `pip install` needed):

```bash
# Size any Hugging Face model and show verified in-stock GPUs
python3 vram_match.py mistralai/NemoChonk-Nano-95B-A7B-Preview --precision int4 --signup-credit

# Price DeepSeek-V4.1-Flash with Engram tables offloaded to host CPU RAM (cuts GPU VRAM ~40%)
python3 vram_match.py deepseek-ai/DeepSeek-V4.1-Flash-1214 --precision int4 --engram-placement host

# Size at Q4 with a $1.50/hr budget and 32K context
python3 vram_match.py meta-models/Muse-Glimmer-1.5-30B --precision q4 --context 32768 --budget 1.50 --rent-now

# Match raw VRAM requirement (e.g. 80 GB) with JSON output
python3 vram_match.py --vram 80 --budget 3.00 --rent-now --json
```

## Use Inside AI Coding Assistants (Zero Auth)

FastGPU also exposes a free remote MCP server (`https://fastgpu.co/api/mcp`) with `list_gpu_prices`, `match_workload`, and `estimate_finetune_cost`:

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

- **Q1 2027 Live Cloud GPU Pricing Matrix**: [fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli)
- **Interactive VRAM & Cost Calculators**: [fastgpu.co/vram-calculator](https://fastgpu.co/vram-calculator?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli) · [LLM Training & Inference Cost Calculator](https://fastgpu.co/tools/llm-training-inference-cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=open-model-vram-cli)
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
