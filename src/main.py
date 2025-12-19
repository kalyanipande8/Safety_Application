import uvicorn
from fastapi import FastAPI
from src.automation.process_manager import ProcessManager
from src.ai_models.gen_ai import GenAIModel

app = FastAPI(title="Safety AI Automation System")

process_manager = ProcessManager()
ai_model = GenAIModel()

@app.get("/")
def root():
    return {"message": "Welcome to the AI-Powered Safety Application Automation System"}

@app.post("/run-process/{process_id}")
def run_process(process_id: str):
    """
    Trigger an automated safety process.
    """
    # 1. Analyze with AI
    ai_analysis = ai_model.analyze_risk(process_id)
    
    # 2. Execute Automation
    result = process_manager.execute_process(process_id, context=ai_analysis)
    
    return {"process_id": process_id, "status": "completed", "result": result}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
