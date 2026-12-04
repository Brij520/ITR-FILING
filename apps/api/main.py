"""Local optional API. Do not bind to a public interface."""
from fastapi import FastAPI, HTTPException
from packages.tax_engine.engine import calculate
app = FastAPI(title='TaxSetu AI – experimental local calculator', docs_url=None, redoc_url=None)
@app.post('/calculate')
def calculate_tax(data: dict):
    try: return calculate(data)
    except ValueError as e: raise HTTPException(status_code=422, detail=str(e)) from e
