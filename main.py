import rag
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
import models, database, schemas, auth
import shutil
import os

app = FastAPI()

models.Base.metadata.create_all(bind=database.engine)

# create uploads folder
if not os.path.exists("uploads"):
    os.makedirs("uploads")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- AUTH ----------------

@app.post("/auth/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(username=user.username, password=user.password)
    db.add(db_user)
    db.commit()
    return {"msg": "User created"}

@app.post("/auth/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    
    if not db_user or db_user.password != user.password:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    token = auth.create_token({"sub": user.username})
    return {"access_token": token}


# ---------------- DOCUMENTS ----------------

@app.post("/documents/upload")
def upload(file: UploadFile = File(...), db: Session = Depends(get_db)):
    
    file_location = f"uploads/{file.filename}"
    
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    doc = models.Document(title=file.filename, file_path=file_location)
    db.add(doc)
    db.commit()

    return {"msg": "Uploaded"}

@app.get("/documents")
def get_docs(db: Session = Depends(get_db)):
    return db.query(models.Document).all()

# ---------------- RAG ----------------

@app.post("/rag/index/{doc_id}")
def index_doc(doc_id: int, db: Session = Depends(get_db)):
    doc = db.query(models.Document).filter(models.Document.id == doc_id).first()
    
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    
    rag.index_document(doc.file_path)
    
    return {"msg": "Document indexed"}


@app.post("/rag/search")
def search(query: str):
    results = rag.search(query)
    return {"results": results}