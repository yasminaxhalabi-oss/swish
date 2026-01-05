from fastapi import FastAPI , Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from router.product import router as productRouter
from router.category import router as categoryRouter
app = FastAPI()
apikey = "12345678apikeysecured"


# @app.middleware("http")
# async def middleware_apikey(request: Request, call_next):
#     if request.headers.get("apikey") != apikey:
#         return JSONResponse (status_code=401, content="Invalid request, unauthorised")
#     response = await call_next(request)
#     return response

@app.get("/")
def hello_world():
    return "hello world"

app.add_middleware(CORSMiddleware,
                                allow_origins=["*"],
                                allow_methods=["*"],
                                allow_headers=["*"])

app.include_router(categoryRouter, prefix="/api/categories", tags=["categories"])
app.include_router(productRouter, prefix="/api/products", tags=["products"])
