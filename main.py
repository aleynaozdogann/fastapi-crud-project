from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from pydantic import BaseModel

app = FastAPI()

engine = create_engine("postgresql://aleynaozdogan@localhost/kullanici_projesi")

class Base(DeclarativeBase):
    pass

class KullaniciDB(Base):
    __tablename__ = "kullanicilar"
    id = Column(Integer, primary_key=True)
    isim = Column(String)
    yas = Column(Integer)

Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)

class Kullanici(BaseModel):
    isim: str
    yas: int

@app.post("/kullanici")
async def kullanici_ekle(kullanici: Kullanici):
    db = SessionLocal()
    yeni = KullaniciDB(isim=kullanici.isim, yas=kullanici.yas)
    db.add(yeni)
    db.commit()
    db.close()
    return{"mesaj": f"{kullanici.isim} eklendi"}

@app.get("/kullanicilar")
async def kullanicilar_getir():
    db = SessionLocal()
    liste = db.query(KullaniciDB).all()
    db.close()
    return liste


@app.delete("/kullanici/{kullanici_id}")
async def kullanici_sil(kullanici_id: int):
    db = SessionLocal()
    kullanici = db.query(KullaniciDB).filter(KullaniciDB.id == kullanici_id ).first()
    db.delete(kullanici)
    db.commit()
    db.close()
    return {"mesaj": "Kullanıcı silindi"}



@app.put("/kullanici/{kullanici_id}")
async def kullanici_guncelle(kullanici_id: int, kullanici: Kullanici):
    db = SessionLocal()
    mevcut = db.query(KullaniciDB).filter(KullaniciDB.id == kullanici_id).first()
    mevcut.isim = kullanici.isim
    mevcut.yas = kullanici.yas
    db.commit()
    db.close()
    return{"mesaj": "Kullanıcı güncellendi"}














