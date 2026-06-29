from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import time
import uuid

app = FastAPI()

# ============ CORS SETUP ============
# Only allow YOUR assigned origin
allowed_origin = "https://dash-258aod.example.com"

app.add_middleware(
    CORSMiddleware,
    allow_origins=[allowed_origin],  # ONLY this origin, NO wildcards!
    allow_credentials=True,
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["*"],
)

# ⚠️ CHANGE THIS TO YOUR EMAIL
MY_EMAIL = "23f1001855@ds.study.iitm.ac.in"

# ============ THE STATS ENDPOINT ============
@app.get("/stats")
async def get_stats(values: str = Query(...)):
    """
    Example: GET /stats?values=1,2,3,4,5
    Returns JSON with statistics
    """
    
    start_time = time.time()
    
    # Parse comma-separated numbers
    try:
        number_list = [int(x.strip()) for x in values.split(",")]
    except ValueError:
        return JSONResponse(
            {"error": "Invalid input. Must be comma-separated integers."},
            status_code=400
        )
    
    if len(number_list) == 0:
        return JSONResponse(
            {"error": "Must provide at least one number."},
            status_code=400
        )
    
    # Calculate statistics
    count = len(number_list)
    total_sum = sum(number_list)
    min_val = min(number_list)
    max_val = max(number_list)
    mean_val = total_sum / count
    
    # Calculate time taken
    process_time = time.time() - start_time
    
    # Generate unique request ID
    request_id = str(uuid.uuid4())
    
    # Build response
    data = {
        "email": MY_EMAIL,
        "count": count,
        "sum": total_sum,
        "min": min_val,
        "max": max_val,
        "mean": round(mean_val, 2)  # Round to ±0.01
    }
    
    # Return with required headers
    return JSONResponse(
        content=data,
        headers={
            "X-Request-ID": request_id,
            "X-Process-Time": f"{process_time:.6f}"
        }
    )


# Health check endpoint
@app.get("/")
async def root():
    return {"message": "API is running"}