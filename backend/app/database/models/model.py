from sqlalchemy import Boolean, Column, Integer, String, Text
from app.database.connection import Base
class Product(Base):
    __tablename__ = "Products"

    id = Column(Integer, primary_key=True, index=True)
    asin = Column(String(50))
    product_title = Column(Text)
    product_price = Column(String(50))
    product_star_rating = Column(String(50))
    product_num_ratings = Column(Integer)
    product_url = Column(String(50))
    product_photo = Column(Text)
    product_num_offers = Column(Integer)
    product_minimum_offer_price = Column(String(50))
    is_best_seller = Column(Boolean)
    is_amazon_choice = Column(Boolean)
    is_prime=Column(Boolean)
    climate_pledge_friendly = Column(Boolean)
    sales_volume = Column(String(50))
    delivery=Column(Text)
    has_variations = Column(Boolean)
    product_badges = Column(String(50))
    product_byline = Column(String(50))