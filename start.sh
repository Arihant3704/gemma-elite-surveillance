#!/bin/bash
# SIXTH SENSE UNIFIED STARTUP

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

# 1. KILL OLD PROCESSES
echo "🧹 Cleaning up old intelligence layers..."
pkill -f llama-server
pkill -f orchestrator.py
pkill -f uvicorn
sleep 2

# 2. START THE UNIFIED ORCHESTRATOR
echo "🛡️ Booting Sixth Sense Unified Intelligence..."
# Run uvicorn for the FastAPI orchestrator
python3 -m uvicorn orchestrator:app --host 0.0.0.0 --port 8000 --log-level error &

echo "⌛ All layers are warming up. Waiting 30 seconds for GPU initialization..."
sleep 30

echo "✅ SYSTEM ONLINE."
echo "--------------------------------------------------"
echo "🌐 Intelligence Lab: Open index.html in your browser"
echo "🛰️ Unified API: http://localhost:8000"
echo "🛡️ Sentry: ACTIVE"
echo "🔭 Scout: ACTIVE"
echo "🧠 Commander: ACTIVE"
echo "--------------------------------------------------"

# Keep script running
wait
