from fastapi.responses import JSONResponse

def ResponseModel(success=True, message="", data={}):
    return {
        "success":success,
        "message":message,
        "data":data
    }