from fastapi import FastAPI
app = FastAPI()
from dtos import ProductDTO

@app.get("/")
def home():
    return "Welcom to Home"

@app.get("/contact")
def contact():
    return "Welcom to Contact"

# types to send data body, header, request headers, query params

@app.post("/creat_product")
def creat_Product(data:ProductDTO):
    data=data.model_dump()  #convert ptdentic data to dictionary
    return {"status":"product created successfully...."}