from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Consent Based User Tracking System")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/track")
def track_user(data: schemas.BehaviorCreate, db: Session = Depends(get_db)):
    record = models.UserBehavior(**data.dict())
    db.add(record)
    db.commit()
    return {"status": "User behavior tracked"}

@app.post("/email")
def save_email(data: schemas.EmailCreate, db: Session = Depends(get_db)):
    record = models.UserEmail(visitor_id=data.visitor_id, email=data.email)
    db.add(record)
    db.commit()
    return {"status": "Email saved with consent"}

@app.get("/analytics")
def get_analytics(db: Session = Depends(get_db)):
    visits = db.query(models.UserBehavior).count()
    emails = db.query(models.UserEmail).count()
    return {
        "total_visits": visits,
        "total_emails": emails
    }
