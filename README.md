# Awesome AI Video, Image & Music API Prompts (2026)

Production-tested prompts, camera movement patterns, and runnable API recipes for **Seedance 2.5**, **Kling 4.0**, **Veo 3.1**, **Wan 3.0**, **HappyWan**, **Nano Banana 3**, **Seedream 5 Pro**, **GPT Image 2**, **Midjourney**, and **Suno** — executable with **one pay-as-you-go API key** (`$1 = 100 credits`, zero subscription) via [Giky API](https://gikyapi.com/).

- **Live Model Catalog (55 models)**: [https://gikyapi.com/models/](https://gikyapi.com/models/)
- **Live Pricing Comparison**: [https://gikyapi.com/pricing/](https://gikyapi.com/pricing/)
- **Hosted MCP Server (Claude Code / Cursor / Codex)**: `https://gikyapi.com/mcp` ([Setup Guide](https://gikyapi.com/docs/mcp/))
- **Official SDKs**: [npm `gikyapi`](https://www.npmjs.com/package/gikyapi) · [CLI `giky-cli`](https://www.npmjs.com/package/giky-cli) · [Vercel AI SDK](https://www.npmjs.com/package/gikyapi-ai-sdk-provider) · [ComfyUI Registry](https://registry.comfy.org/nodes/comfyui-gikyapi) · [n8n Node](https://www.npmjs.com/package/n8n-nodes-gikyapi)

---

## 1. Cinema & Commercial Video Prompts (Seedance 2.5 / Kling 4.0 / Veo 3.1 / Wan 3.0)

### 1.1 Luxury E-Commerce Product Reveal (`kling-4-0` / `seedance-2-5`)
```text
Macro 85mm studio dolly-in on a frosted amber glass skincare dropper bottle resting on wet black basalt stone. Soft overhead rim light catches fine water droplets sliding down the glass; slow 3-second orbital pan, shallow depth of field, 24fps commercial color grade, no text overlays.
```

### 1.2 UGC Founder Hook & Talking Product Demo (`veo-3-1-standard` / `happy-wan`)
```text
Handheld iPhone 16 Pro vertical 9:16 shot in a sunlit modern apartment kitchen. Natural morning window light, creator lifts a matte ceramic pour-over coffee kettle toward the lens, steam rising smoothly, subtle authentic camera micro-shake, crisp conversational realism.
```

### 1.3 FPV Architectural Fly-Through (`seedance-2-0-fast` / `wan-3-0`)
```text
Smooth single-take FPV drone shot gliding through floor-to-ceiling glass doors of a minimalist Kyoto cedar courtyard into a sunlit interior atrium, warm golden-hour volumetric rays, ultra-stable gimbal motion, architectural digest cinematography.
```

### 1.4 Stylized 2D Anime Action Sakuga (`kling-4-0` / `seedance-2-5-flash`)
```text
High-frame-rate Japanese anime sakuga sequence: rain-soaked Neo-Tokyo rooftop at dusk, neon cyan reflections rippling on puddles, protagonist draws a glowing katana with crisp impact frames, dynamic low-angle tracking camera, theatrical anime lighting.
```

---

## 2. Studio Product & Brand Image Prompts (Nano Banana 3 / Seedream 5 Pro / GPT Image 2)

### 2.1 High-Conversion Amazon / Shopify Hero Packshot (`nano-banana-3`)
```text
Clean studio product photograph of brushed titanium wireless headphones angled at 35 degrees on warm travertine pedestal, diffused key light from top-left, subtle shadow falloff, ultra-sharp metallic texture, minimalist editorial composition, 16:9.
```

### 2.2 Typography Poster & Landing Hero (`gpt-image-2` / `seedream-5-pro`)
```text
Swiss international typographic style poster on warm off-white cotton paper stock, bold geometric cobalt blue and vermilion shapes, crisp legible headline "BUILD FASTER", balanced negative space, print-ready graphic design.
```

---

## 3. Run Any Prompt in 10 Seconds

### cURL (Async Submit + Poll with Idempotency)
```bash
export GIKY_API_KEY="giky_your_key"

curl -sS -X POST https://gikyapi.com/v1/tasks \
  -H "Authorization: Bearer $GIKY_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "model": "kling-4-0",
    "operation": "text-to-video",
    "input": {
      "prompt": "Macro 85mm studio dolly-in on a frosted amber glass bottle on wet basalt stone, 24fps commercial grade",
      "aspect_ratio": "16:9"
    }
  }'
```

### Node.js (`npm install gikyapi`)
```js
import { GikyClient } from "gikyapi";
const client = new GikyClient({ apiKey: process.env.GIKY_API_KEY });
const result = await client.runTask({
  model: "seedance-2-5",
  operation: "text-to-video",
  input: { prompt: "Golden hour ocean waves breaking in slow motion, 35mm cinema" }
});
console.log(result.outputs);
```

### Claude Code / Cursor Hosted MCP (Zero Local Install)
```json
{
  "mcpServers": {
    "gikyapi": {
      "type": "streamable-http",
      "url": "https://gikyapi.com/mcp"
    }
  }
}
```

---

## 4. Featured Live Models on Giky API

| Model Slug | Name | Modality | Docs & Live Credit Rate |
| --- | --- | --- | --- |
| `ai-lip-sync` | AI Lip Sync Video | video | [Live Docs & Pricing](https://gikyapi.com/models/ai-lip-sync/) |
| `ai-motion-control` | AI Motion Control | video | [Live Docs & Pricing](https://gikyapi.com/models/ai-motion-control/) |
| `ai-talking-avatar` | AI Talking Avatar | video | [Live Docs & Pricing](https://gikyapi.com/models/ai-talking-avatar/) |
| `ai-video-bg-remover` | AI Video Background Remover | video | [Live Docs & Pricing](https://gikyapi.com/models/ai-video-bg-remover/) |
| `ai-video-dubbing` | AI Video Dubbing & Translation | video | [Live Docs & Pricing](https://gikyapi.com/models/ai-video-dubbing/) |
| `ai-video-subtitles` | AI Video Subtitles & Captions | video | [Live Docs & Pricing](https://gikyapi.com/models/ai-video-subtitles/) |
| `dreamina` | Dreamina | video | [Live Docs & Pricing](https://gikyapi.com/models/dreamina/) |
| `google-flow` | Google Flow | video | [Live Docs & Pricing](https://gikyapi.com/models/google-flow/) |
| `happy-wan` | Happy Wan | video | [Live Docs & Pricing](https://gikyapi.com/models/happy-wan/) |
| `higgsfield` | Higgsfield | video | [Live Docs & Pricing](https://gikyapi.com/models/higgsfield/) |
| `kling-4-0` | Kling 4.0 | video | [Live Docs & Pricing](https://gikyapi.com/models/kling-4-0/) |
| `minimax-h3` | MiniMax H3 | video | [Live Docs & Pricing](https://gikyapi.com/models/minimax-h3/) |
| `adobe-firefly` | Adobe Firefly | image | [Live Docs & Pricing](https://gikyapi.com/models/adobe-firefly/) |
| `ai-bg-remover` | AI Cutout & Layer Split | image | [Live Docs & Pricing](https://gikyapi.com/models/ai-bg-remover/) |
| `ai-image-outpainter` | AI Image Outpainter & Extender | image | [Live Docs & Pricing](https://gikyapi.com/models/ai-image-outpainter/) |
| `ai-photo-eraser` | AI Photo Watermark & Object Eraser | image | [Live Docs & Pricing](https://gikyapi.com/models/ai-photo-eraser/) |
| `ai-photo-relight` | AI Photo Relight & Restore | image | [Live Docs & Pricing](https://gikyapi.com/models/ai-photo-relight/) |
| `ai-product-backdrop` | AI Product Studio Backdrop | image | [Live Docs & Pricing](https://gikyapi.com/models/ai-product-backdrop/) |
| `ai-text-to-3d` | Text to 3D Model | image | [Live Docs & Pricing](https://gikyapi.com/models/ai-text-to-3d/) |
| `ai-vector-svg` | AI Vector SVG Generator | image | [Live Docs & Pricing](https://gikyapi.com/models/ai-vector-svg/) |
| `ai-virtual-try-on` | AI Virtual Try-On | image | [Live Docs & Pricing](https://gikyapi.com/models/ai-virtual-try-on/) |
| `canva-ai` | Canva AI | image | [Live Docs & Pricing](https://gikyapi.com/models/canva-ai/) |
| `ai-sound-effects` | AI Sound Effects & Video Foley | music | [Live Docs & Pricing](https://gikyapi.com/models/ai-sound-effects/) |
| `ai-vocal-isolator` | AI Vocal Remover & Audio Isolation | music | [Live Docs & Pricing](https://gikyapi.com/models/ai-vocal-isolator/) |
| `ai-voiceover-tts` | AI Voiceover & Multilingual TTS | music | [Live Docs & Pricing](https://gikyapi.com/models/ai-voiceover-tts/) |
| `suno` | Suno | music | [Live Docs & Pricing](https://gikyapi.com/models/suno/) |

Full machine-readable JSON catalog: [`https://gikyapi.com/api/catalog`](https://gikyapi.com/api/catalog)
