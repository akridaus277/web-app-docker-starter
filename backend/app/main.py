from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from config import Settings
from pydantic import BaseModel
from typing import List, Optional
from google.cloud import firestore
import os

settings = Settings()
app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Firestore client initialization
db = firestore.Client(database='fastapi-db')

# Pydantic model for data validation
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

@app.middleware("http")
async def https_redirect_middleware(request: Request, call_next):
    # Hanya redirect jika X-Forwarded-Proto tidak ada dan scheme bukan https
    forwarded_proto = request.headers.get("X-Forwarded-Proto")
    if forwarded_proto and forwarded_proto == "https":
        # Jika request datang dari HTTPS, abaikan
        pass
    elif not forwarded_proto and request.url.scheme == "https":
        # Jika tidak ada header dan scheme adalah https, abaikan
        pass
    # Tapi jika kamu tidak sengaja redirect ke http, hapus redirect itu
    response = await call_next(request)
    return response

@app.get("/hello/")
def read_items():
    return "HELLO WORLD FIRESTORE"

# Route to create an item
@app.post("/items/", response_model=Item)
def create_item(item: Item):
    item_dict = item.model_dump()
    doc_ref = db.collection('items').document()  # Auto-generated ID
    doc_ref.set(item_dict)
    return item

# Route to read all items
@app.get("/items/", response_model=List[Item])
def read_items():
    docs = db.collection('items').stream()
    items = []
    for doc in docs:
        item_data = doc.to_dict()
        item_data['id'] = doc.id  # Add document ID if needed
        items.append(Item(**item_data))
    return items

# Optional: Get one item by ID
@app.get("/items/{item_id}", response_model=Item)
def read_item(item_id: str):
    doc = db.collection('items').document(item_id).get()
    if not doc.exists:
        raise HTTPException(status_code=404, detail="Item not found")
    item_data = doc.to_dict()
    item_data['id'] = doc.id
    return Item(**item_data)

# Optional: Update an item
@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: str, item: Item):
    doc_ref = db.collection('items').document(item_id)
    doc_ref.update(item.model_dump())
    return item

# Optional: Delete an item
@app.delete("/items/{item_id}")
def delete_item(item_id: str):
    db.collection('items').document(item_id).delete()
    return {"message": "Item deleted successfully"}