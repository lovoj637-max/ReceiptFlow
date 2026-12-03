from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session
from screper import scrape_product_data
import model
import schema
from database import Base, engine, get_db

# Automatically create database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Price Intelligence & Alert API",
    description="A backend service to track product prices over time.",
    version="1.0.0",
)


@app.post(
    "/products/",
    response_model=schema.ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(product: schema.ProductCreate, db: Session = Depends(get_db)):
    """Add a new product URL to track."""
    existing_product = (
        db.query(model.Product).filter(model.Product.url == product.url).first()
    )
    if existing_product:
        raise HTTPException(
            status_code=400, detail="Product with this URL is already tracked."
        )

    db_product = model.Product(
        title=product.title,
        url=product.url,
        target_price=product.target_price,
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@app.get("/products/", response_model=list[schema.ProductResponse])
def list_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Retrieve a list of all tracked products."""
    products = db.query(model.Product).offset(skip).limit(limit).all()
    return products


@app.get(
    "/products/{product_id}/history", response_model=schema.ProductResponse
)
def get_product_history(product_id: int, db: Session = Depends(get_db)):
    """Get a specific product and its pricing history logs."""
    product = (
        db.query(model.Product)
        .filter(model.Product.id == product_id)
        .first()
    )
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Remove a product from tracking."""
    product = (
        db.query(model.Product)
        .filter(model.Product.id == product_id)
        .first()
    )
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()
    return None
@app.post(
    "/products/{product_id}/scrape", response_model=schema.ProductResponse
)
def trigger_product_scrape(product_id: int, db: Session = Depends(get_db)):
    """Run the web scraper for a specific tracked product and save a new price log."""
    product = (
        db.query(models.Product)
        .filter(models.Product.id == product_id)
        .first()
    )
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # 1. Call your scraper function using the product's URL
    scraped_data = scrape_product_data(product.url)
    if not scraped_data:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve data from the target website.",
        )

    # 2. Create and save a new price log entry in the database
    price_log = models.PriceLog(
        product_id=product.id, price=scraped_data["price"]
    )
    db.add(price_log)
    db.commit()
    db.refresh(product)

    return product