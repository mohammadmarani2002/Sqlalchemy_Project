from aqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from aqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine('sqlite:///market.db')
engine.connect()

Base = declarative_base()

#===================================
class Customer(Base):
    __tablename__ = 'customers_info'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    address = Column(String)

    orders_relation = relationship('Order', back_populates='customers_relation')

#======================================
class Order(Base):
    __tablename__ = 'orders_info'

    id = Column(Integer, primary_key=True)
    product_name = Column(String)
    quantity = Column(Integer)
    price = Column(Float)

    Customer_id = Column(Integer, ForeignKey('Customers_info.id'))
    Customers_relation = relationship('Customer', back_populates='orders_relation')

#================================
Base.metadata.create_all(engine)


#=====================================
Session = sessionmaker(bind=engine)
session_local = Session()

#=====================================
customer_1 = Customer(name='Ali', address='Ahwaz')
customer_2 = Customer(name='Sina', address='Tehran')
session_local.add_all([customer_1, customer_2])
session_local.commit()

#==========================
order_1 = Order(product_name='Mobile', quantity=2, price=10500, customer_id=1)
order_2 = Order(product_name='laptop', quantity=3, price=10500, customer_id=1)
session_local.add_all([order_1, order_2])
session_local.commit()

#==========================
customer = session_local.query(Customer).filter_by(id=1).first()
print(customer.name)
print(customer.address)
print('*' * 30)

customer_orders = customer.orders_relation
for order in customer_orders:
    print(order.product_name)
    print(order.price)
    print('*' * 30)
