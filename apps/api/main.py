"""Experimental, unauthenticated local-only web interface and API."""
from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from packages.tax_engine.engine import calculate
from packages.workflow.review import review

WEB = Path(__file__).resolve().parent.parent / 'web'
app = FastAPI(title='TaxSetu AI – experimental local calculator', docs_url=None, redoc_url=None)
app.mount('/assets', StaticFiles(directory=WEB), name='assets')

@app.middleware('http')
async def limit_requests(request: Request, call_next):
    # Limit input before JSON decoding; never log request bodies.
    if request.method in ('POST', 'PUT', 'PATCH'):
        body = bytearray()
        async for chunk in request.stream():
            body.extend(chunk)
            if len(body) > 1_100_000:
                return JSONResponse({'detail': 'Request exceeds size limit'}, status_code=413)
        request._body = bytes(body)
    response = await call_next(request)
    response.headers['Cache-Control'] = 'no-store'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['Content-Security-Policy'] = "default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
    return response

@app.get('/')
def dashboard():
    return FileResponse(WEB / 'index.html')

@app.post('/calculate')
def calculate_tax(data: dict):
    try: return calculate(data)
    except ValueError as e: raise HTTPException(status_code=422, detail=str(e)) from e

@app.post('/review')
def review_evidence(data: dict):
    if set(data) != {'tax_input', 'csv', 'verified_rows'}:
        raise HTTPException(status_code=422, detail='Expected tax_input, csv and verified_rows')
    try: return review(data['tax_input'], data['csv'], data['verified_rows'])
    except (ValueError, TypeError) as e: raise HTTPException(status_code=422, detail=str(e)) from e
