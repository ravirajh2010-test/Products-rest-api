"""Custom exceptions and error handling"""
from fastapi import HTTPException, status


class ProductNotFound(HTTPException):
    """Exception raised when product is not found"""
    def __init__(self, product_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found"
        )


class ProductAlreadyExists(HTTPException):
    """Exception raised when product SKU already exists"""
    def __init__(self, sku: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Product with SKU '{sku}' already exists"
        )


class UnauthorizedAction(HTTPException):
    """Exception raised when user is not authorized for action"""
    def __init__(self, message: str = "Only admin users can perform this action"):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=message
        )


class InvalidRequest(HTTPException):
    """Exception raised for invalid request data"""
    def __init__(self, detail: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail
        )
