from sqlalchemy import create_engine, String, Column, Integer, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base 
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker


engine = create_engine('sqlite:///shop.db')
SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True)
    


class Product(Base):
    __tablename__ = 'products'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)

class Order(Base):
    __tablename__ = 'orders'
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'))
    product_id: Mapped[int] = mapped_column(Integer, ForeignKey('products.id'))
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    user = relationship('User', backref='orders')
    product = relationship('Product', backref='orders')
    
#Create tables    
Base.metadata.create_all(engine) 

      
    
#create objects    
user1 = User(name='Alice', email='alice@example.com')
user2 = User(name='Bob', email='bob@example.com')

#products
iphone = Product(name='iphone', price=400)
book = Product(name='book', price=20)
pencil = Product(name='pencil', price=5)

#orders
order1 = Order(user=user1, product=iphone, quantity=1)
order2 = Order(user=user1, product=book, quantity=2)
order3 = Order(user=user2, product=pencil, quantity=5)
order4 = Order(user=user2, product=iphone, quantity=1)

#add to session
session.add_all([
    user1, user2,
    iphone, book, pencil,
    order1, order2, order3, order4
])

session.commit()

#display information
print("Users:")
for user in session.query(User).all():
    print(f" - {user.name} ({user.email})")
    
print("\nProducts:")
for product in session.query(Product).all():
    print(f" - {product.name}: ${product.price}")

print("\nOrders:")
for order in session.query(Order).all():
    print(f" - {order.user.name} ordered {order.quantity} x {order.product.name}")
    
    
#update to pencils price
pencil.price = 4
session.commit()

print(f"\nUpdated pencil price: ${pencil.price}")


#delete user
user_to_delete = session.get(User, 1)

for order in user_to_delete.orders:
    session.delete(order)
    
session.delete(user_to_delete)
session.commit()
    


