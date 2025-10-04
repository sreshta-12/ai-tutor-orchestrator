from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from app.models import OrchestrateRequest, OrchestrateResponse, ErrorResponse
from app.extractor import extract_parameters
from app.dispatcher import dispatch_tool
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Task2 Orchestrator", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/orchestrate", response_model=OrchestrateResponse, responses={400: {"model": ErrorResponse}})
async def orchestrate(req: OrchestrateRequest):
    # Extract parameters from chat history + message + user_info
    try:
        extraction = extract_parameters(req.user_info, req.chat_history, req.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    # If extractor indicates missing params, return that explicitly so callers may follow-up
    if extraction.get("missing_params"):
        return JSONResponse(status_code=200, content={
            "status":"needs_more_info",
            "data": None,
            "missing_params": extraction["missing_params"],
            "inferred": extraction.get("inferred", {})
        })

    # Otherwise dispatch to tool
    try:
        result = dispatch_tool(extraction["tool_name"], extraction["tool_input"], req.user_info)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {"status":"success","data": result, "missing_params": []}
