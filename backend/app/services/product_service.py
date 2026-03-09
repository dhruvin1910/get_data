from app.database.models.model import Product

def store_products(db, products):
    try:
        inserted_count = 0

        for item in products:

            existing = db.query(Product).filter(Product.asin == item.get("asin")).first()

            if not existing:

                product = Product(
                    asin=item.get("asin"),
                    product_title=item.get("product_title"),
                    product_price=item.get("product_price"),
                    product_star_rating=item.get("product_star_rating"),
                    product_num_ratings=item.get("product_num_ratings"),
                    product_url=item.get("product_url"),
                    product_photo=item.get("product_photo"),
                )

                db.add(product)
                inserted_count += 1

        db.commit()

        return inserted_count

    except Exception as e:
        db.rollback()
        raise Exception(f"Database error: {str(e)}")