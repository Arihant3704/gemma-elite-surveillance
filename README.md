# Sixth Sense: Agentic Security Studio 🛡️🚀

**Winner of the "Elite AI Surveillance" Stack (Concept)**

Sixth Sense is a high-performance, local-inference security intelligence system designed for the **Gemma-4 Competition**. It integrates a tri-layered "Elite Stack" to provide instant alerts, semantic verification, and tactical reasoning—all running on a single local GPU.

TWO STATUS 
*Status: SECURE - Stand Down Protocol active.*
*Status: EMERGENCY - Tactical Interdiction initiated .*

## 📸 Field Testing Gallery
### 🛡️ CASE 01: Fire Detection (Warehouse)
![Fire Alert](images/fire_alert.png)
> **Scout Analysis**: Active FIRE or SMOKE detected.
> **Commander Plan**: Activate emergency alarms, initiate rapid evacuation, and contact emergency services.

### 🗡️ CASE 02: Weapon Detection (Low Light)
![Knife Alert](images/knife_alert.png)
> **Scout Analysis**: Subject confirmed in dark alleyway with a knife in hand.
> **Commander Plan**: Neutralize weapon threat, establish observation perimeter, and alert backup.

## 🧠 The "Elite Stack" Architecture
Unlike standard surveillance systems that only detect "objects," Sixth Sense uses a hierarchical brain:

1.  **Layer 1: The Sentry (YOLO-World)**
    *   **Latency**: ~30ms
    *   **Role**: Continuous Open-Vocabulary monitoring. It catches motion and specific objects (fire, weapons, intruders) instantly.
2.  **Layer 2: The Scout (SmolVLM)**
    *   **Latency**: ~400ms
    *   **Role**: Semantic Verification. It provides a visual narrative to prevent false alarms and confirm threats that the Sentry might miss (e.g., a "red light" vs. actual "fire").
3.  **Layer 3: The Commander (Gemma-4 E2B)**
    *   **Latency**: ~10s (Streaming)
    *   **Role**: Tactical Reasoning. It analyzes the Scout's report and creates a 3-phase strategic Action Plan (Evacuation, Neutralization, or Investigation).

## ✨ Key Features
- **Zero-Latency Orchestration**: Uses persistent `llama-server` instances for near-instant transitions between vision and reasoning.
- **Ultra-Efficient**: The entire 3-model stack runs in only **~4.4GB of VRAM**, making it perfect for edge devices like the RTX A2000 or consumer laptops.
- **Agentic Logic**: The Commander uses "Thinking Tokens" to logically analyze threats before delivering a plan.
- **Privacy First**: 100% local inference. No data leaves your network.

## 📊 Hardware & VRAM Footprint
Benchmarked on **NVIDIA RTX A2000 (12GB)**. This project is designed to run on any 8GB+ VRAM GPU.

| Layer | Component | VRAM Usage |
|-------|-----------|------------|
| 🛡️ Sentry | YOLO-World | ~940 MiB |
| 🔭 Scout | SmolVLM (Q8) | ~1.1 GiB |
| 🧠 Commander | Gemma-4 (Q4) | ~2.3 GiB |
| **TOTAL** | **Sixth Sense Stack** | **~4.4 GiB** |

## 🏎️ Hardware Scaling Matrix
The **Sixth Sense** stack is highly optimized for efficiency. While we developed it on the **NVIDIA RTX A2000**, it scales linearly with CUDA core counts and Tensor core generations.

| Layer | RTX A2000 (Tested) | RTX 4060 (Pro) | RTX 5060 (Blackwell)* |
| :--- | :--- | :--- | :--- |
| **Sentry (Reflex)** | ~30ms | ~12ms | **<8ms** |
| **Scout (Vision)** | ~400ms | ~180ms | **~120ms** |
| **Commander (Reasoning)** | 24 t/s | 45 t/s | **85+ t/s** |
| **Total Response Time** | ~1.2s | ~0.4s | **~0.2s** |

*\*Projected performance based on Blackwell architecture benchmarks.*

## 🚀 Getting Started

### 1. Prerequisites
- NVIDIA GPU (RTX 3060/4060 or A2000 recommended)
- `llama-server` (from llama.cpp)
- Python 3.10+

### 2. Models Required (GGUF)
- `yolov8s-world.pt`
- `SmolVLM-500M-Instruct-Q8_0.gguf`
- `google_gemma-4-E2B-it-Q4_K_M.gguf`

### 3. Run the Studio
```bash
./setup.sh  # Download models & deps
./start.sh  # Launch the intelligence grid
```

## 📊 Performance Benchmarks
- **Sentry Detection**: 30ms
- **Scout Vision Analysis**: 400ms
- **Commander Reasoning**: 24.5 tokens/sec

---
*Developed for the Gemma-4 competition. "Thinking is the new Sensing."*
