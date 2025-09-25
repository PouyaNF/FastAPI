from typing import List

# Extend fake user with role
fake_user = {
    "username": "alice",
    "password": "wonderland",
    "roles": ["user", "admin"]
}

# Dependency to extract roles from JWT
def get_current_user_roles(token: str = Depends(oauth2_scheme)) -> List[str]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        roles = payload.get("roles", [])
        if not isinstance(roles, list):
            raise HTTPException(status_code=403, detail="Invalid roles in token")
        return roles
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


@app.get("/admin")
def read_admin(roles: List[str] = Depends(get_current_user_roles)):
    if "admin" not in roles:
        raise HTTPException(status_code=403, detail="Admins only")
    return {"message": "Welcome, admin! You have full access."}
