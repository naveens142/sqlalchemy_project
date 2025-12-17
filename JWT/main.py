# main.py
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from JWT.auth import authenticate_user, create_access_token, get_current_user
from JWT.models import Token

app = FastAPI()

@app.get('/')
def home():
    return {'message' : 'this is header endpoint'}

@app.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )

    access_token = create_access_token(
        data={"sub": user.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@app.get("/protected")
def protected_route(current_user=Depends(get_current_user)):
    return {
        "message": f"Hello {current_user['username']}, this is a protected route"
    }
