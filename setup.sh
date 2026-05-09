#!/bin/bash
set -e

echo "---------------------------------------"
echo "   SIXTH SENSE: MISSION SETUP"
echo "---------------------------------------"

# 1. Install System Dependencies
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    sudo apt-get update && sudo apt-get install -y build-essential cmake git curl python3-pip python3-venv
elif [[ "$OSTYPE" == "darwin"* ]]; then
    brew install cmake python git
fi

# 2. Virtual Environment & Dependencies
echo "[1/3] Configuring Python Environment..."
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install huggingface_hub

# 3. Download the "Elite Stack" Models
echo "[2/3] Downloading Intelligence Suite..."
mkdir -p models

# Scout (SmolVLM)
huggingface-cli download ggml-org/SmolVLM-500M-Instruct-GGUF SmolVLM-500M-Instruct-Q8_0.gguf --local-dir models --local-dir-use-symlinks False
huggingface-cli download ggml-org/SmolVLM-500M-Instruct-GGUF mmproj-SmolVLM-500M-Instruct-Q8_0.gguf --local-dir models --local-dir-use-symlinks False

# Commander (Gemma-4 Reasoning)
huggingface-cli download google/gemma-4-E2B-it-GGUF google_gemma-4-E2B-it-Q4_K_M.gguf --local-dir models --local-dir-use-symlinks False

# Sentry (YOLO-World) - Handled by Python script but verified here
python3 -c "from ultralytics import YOLOWorld; YOLOWorld('yolov8s-world.pt')"

# 4. Build llama-server
if [ ! -f "llama-server" ]; then
    echo "[3/3] Building llama.cpp Inference Engine..."
    git clone https://github.com/ggerganov/llama.cpp
    cd llama.cpp
    mkdir build && cd build
    if command -v nvidia-smi &> /dev/null; then
        cmake .. -DGGML_CUDA=ON
    else
        cmake .. -DGGML_CUDA=OFF
    fi
    make -j$(nproc)
    cp bin/llama-server ../../
    cd ../../
fi

chmod +x start.sh
echo "---------------------------------------"
echo "✅ MISSION READY: Run ./start.sh"
echo "---------------------------------------"
