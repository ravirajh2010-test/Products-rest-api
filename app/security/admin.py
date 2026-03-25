"""Security and authentication utilities"""
from fastapi import Header, HTTPException, status
from typing import Optional


async def verify_admin_user(x_admin_token: Optional[str] = Header(None)) -> bool:
    """
    Verify if the request is from an admin user.
    
    For this implementation, we use a simple header-based approach.
    In production, use JWT tokens or proper OAuth2.
    
    Args:
        x_admin_token: Admin token from header
        
    Returns:
        bool: True if admin, raises exception otherwise
    """
    if not x_admin_token or x_admin_token != "admin-secret-token":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin users can perform this action"
        )
    return True
