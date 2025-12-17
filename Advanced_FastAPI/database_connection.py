from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

# dependency function
def get_db():
    db = {'connection' : 'mocke_db_connection'}
    try:
        yield db
    finally:
        db.close()

# end point
@app.get("/home")
def home(db = Depends(get_db)):
    return {'db_status' : db['connection']}