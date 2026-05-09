import subprocess, time, requests, base64, os, signal, json, sys, cv2
import numpy as np
from ultralytics import YOLOWorld
from fastapi import FastAPI, Request, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# CONFIGURATION
PROJECT_DIR = '/home/docketrun/smolvlm'
BINARY = os.path.join(PROJECT_DIR, 'llama-server')
V_MODEL = os.path.join(PROJECT_DIR, 'models/SmolVLM-500M-Instruct-Q8_0.gguf')
V_PROJ = os.path.join(PROJECT_DIR, 'models/smolvlm-mmproj.gguf')
R_MODEL = os.path.join(PROJECT_DIR, 'models/google_gemma-4-E2B-it-Q4_K_M.gguf')
LOG_FILE = os.path.join(PROJECT_DIR, 'intelligence_logs.json')

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class SixthSenseStudio:
    def __init__(self):
        print('🛡️ [LAYER 1] Booting Sentry (YOLO-World)...')
        self.sentry = YOLOWorld('yolov8s-world.pt')
        self.sentry.set_classes(['fire', 'smoke', 'flame', 'glow', 'knife', 'blade', 'handheld weapon', 'person', 'backpack', 'weapon'])
        self.v_proc = None
        self.r_proc = None

    def start_servers(self):
        print('🔭 [LAYER 2] Starting Persistent Scout Server...')
        cmd_v = [BINARY, '-m', V_MODEL, '--mmproj', V_PROJ, '-ngl', '99', '--port', '8080', '--no-jinja', '--log-disable']
        self.v_proc = subprocess.Popen(cmd_v, preexec_fn=os.setsid, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        print('🧠 [LAYER 3] Starting Persistent Commander Server...')
        cmd_r = [BINARY, '-m', R_MODEL, '--port', '8081', '--ctx-size', '4096', '--n-predict', '-1', '--n-gpu-layers', '99', '--threads', '8', '--log-disable']
        self.r_proc = subprocess.Popen(cmd_r, preexec_fn=os.setsid, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print('⌛ Warmup complete.')

    def sentry_scan(self, image_bytes):
        # Convert bytes to numpy for YOLO
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        # Drop confidence to 0.1 to catch small/dark weapons
        results = self.sentry.predict(img, conf=0.1, verbose=False)
        detections = []
        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = self.sentry.names[cls]
                detections.append(label)
        return list(set(detections))

studio = SixthSenseStudio()

@app.on_event("startup")
async def startup():
    studio.start_servers()

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    contents = await file.read()
    
    # Layer 1: Sentry Scan
    sentry_results = studio.sentry_scan(contents)
    sentry_status = "HAZARD DETECTED" if sentry_results else "NO IMMEDIATE HAZARD"
    
    # Base64 for Vision model
    base64_image = base64.b64encode(contents).decode('utf-8')
    
    return {
        "sentry": {
            "status": sentry_status,
            "objects": sentry_results
        },
        "image_data": base64_image
    }

@app.get("/logs")
async def get_logs():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r') as f:
            try: return json.load(f)
            except: return []
    return []

@app.post("/save_log")
async def save_log(request: Request):
    data = await request.json()
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r') as f:
            try: logs = json.load(f)
            except: logs = []
    
    logs.append({
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "image": data.get("image", "CAM-01"),
        "scout_data": data.get("scout_data", ""),
        "commander_plan": data.get("commander_plan", "")
    })
    
    with open(LOG_FILE, 'w') as f:
        json.dump(logs, f, indent=4)
    return {"status": "success"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
