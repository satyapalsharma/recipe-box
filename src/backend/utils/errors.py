class RecipeBoxException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class NotFoundException(RecipeBoxException):
    def __init__(self, resource: str):
        super().__init__(f"{resource} not found", status_code=404)

class UnauthorizedException(RecipeBoxException):
    def __init__(self):
        super().__init__("Unauthorized", status_code=401)

class ForbiddenException(RecipeBoxException):
    def __init__(self):
        super().__init__("Forbidden", status_code=403)

class ValidationException(RecipeBoxException):
    def __init__(self, message: str):
        super().__init__(message, status_code=422)
