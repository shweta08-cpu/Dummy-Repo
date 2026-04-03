def success_response(data, message="Success"):
    return {
        "status": "success",
        "message": message,
        "data": data
    }

def error_response(message, details=None):
    return {
        "status": "error",
        "message": message,
        "details": details
    }