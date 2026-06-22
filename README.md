# Relational Databases with SQLAlchemy

An assignment project demonstrating comprehensive knowledge of relational database design, SQL implementation, and Python ORM (Object-Relational Mapping) using SQLAlchemy.

## Project Overview

This SQL Databases assignment showcases the design and implementation of relational databases, data models, relationships, and database operations using SQLAlchemy as the ORM layer in Python.

## Tech Stack

- **Python** - 97.1%
- **C++** - 2.0%
- **C** - 0.5%
- **PowerShell** - 0.2%
- **Cython** - 0.2%
- **JavaScript** - <0.1%

### Key Technologies

- **SQLAlchemy** - Python SQL Toolkit and Object-Relational Mapper
- **SQLite/PostgreSQL** - Database engines
- **Python** - Backend language

## Features

- 🗄️ Relational database design
- 🔗 Entity relationships (One-to-Many, Many-to-Many, etc.)
- 🏛️ Database schema implementation
- 🔍 Complex queries and filtering
- 📝 CRUD operations
- 🔄 Data migrations
- 🧪 Comprehensive testing
- 📊 Data validation

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip or conda
- Virtual environment (optional but recommended)
- PostgreSQL/SQLite (depending on configuration)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/prellwitzdarian/Relational-Databases-with-SQLAlchemy.git
cd Relational-Databases-with-SQLAlchemy
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up the database:
```bash
python create_db.py  # or appropriate setup script
```

5. Run the project:
```bash
python main.py
```

## Project Structure

```
Relational-Databases-with-SQLAlchemy/
├── models/
│   ├── __init__.py
│   ├── base.py
│   ├── user.py
│   ├── product.py
│   └── order.py
├── database.py
├── queries.py
├── migrations/
├── tests/
├── requirements.txt
├── create_db.py
├── README.md
└── main.py
```

## Database Schema

### Core Models

- **Users** - User information and authentication
- **Products** - Product catalog
- **Orders** - Order management
- **OrderItems** - Order line items
- **Categories** - Product categories

### Relationships

```
User (1) ──── (Many) Orders
Product (1) ──── (Many) OrderItems
Order (1) ──── (Many) OrderItems
Category (1) ──── (Many) Products
```

## SQLAlchemy Features Demonstrated

### Models
- Declarative base classes
- Column definitions and constraints
- Primary and foreign keys
- Relationships and backrefs

### Queries
- Filtering and ordering
- Joins and eager loading
- Aggregation functions
- Complex WHERE clauses

### Session Management
- Session creation and cleanup
- Transaction handling
- Commit and rollback operations

## Usage

### Create Database
```python
from database import create_database
create_database()
```

### Create Records
```python
from models import User, Session

session = Session()
user = User(name="John Doe", email="john@example.com")
session.add(user)
session.commit()
```

### Query Records
```python
from models import User, Session

session = Session()
users = session.query(User).filter(User.email.like('%@example.com')).all()
```

### Update Records
```python
user.name = "Jane Doe"
session.commit()
```

### Delete Records
```python
session.delete(user)
session.commit()
```

## Running Tests

```bash
pytest
# or
python -m unittest discover
```

## Learning Outcomes

This project demonstrates proficiency in:
- Relational database design principles
- Normalization (1NF, 2NF, 3NF)
- Entity-Relationship (ER) modeling
- SQLAlchemy ORM usage
- SQL query optimization
- Database indexing
- Foreign key constraints
- Data validation
- Transaction management
- Python database programming

## Key Concepts

1. **Normalization** - Reducing data redundancy
2. **Relationships** - One-to-Many, Many-to-Many, One-to-One
3. **Constraints** - Primary keys, foreign keys, unique constraints
4. **Queries** - SELECT, JOIN, GROUP BY, ORDER BY
5. **Transactions** - ACID properties
6. **Indexing** - Performance optimization

## Database Design

### Tables

**users table**
- id (Primary Key)
- name (String)
- email (String, Unique)
- created_at (DateTime)

**products table**
- id (Primary Key)
- name (String)
- price (Float)
- category_id (Foreign Key)
- created_at (DateTime)

**orders table**
- id (Primary Key)
- user_id (Foreign Key)
- order_date (DateTime)
- total_amount (Float)
- status (String)

**order_items table**
- id (Primary Key)
- order_id (Foreign Key)
- product_id (Foreign Key)
- quantity (Integer)
- unit_price (Float)

## Configuration

Database connection string can be configured via:
- Environment variables
- config.py file
- Database URL in code

Example SQLite:
```python
DATABASE_URL = "sqlite:///./test.db"
```

Example PostgreSQL:
```python
DATABASE_URL = "postgresql://user:password@localhost/dbname"
```

## Query Examples

### Filtering
```python
# Get all products with price < 100
session.query(Product).filter(Product.price < 100).all()

# Get users by email
session.query(User).filter_by(email="user@example.com").first()
```

### Joins
```python
# Get orders with user information
session.query(Order, User).join(User).all()

# Get products in orders
session.query(Product).join(OrderItem).all()
```

### Aggregation
```python
# Count total products
session.query(Product).count()

# Get average price
session.query(func.avg(Product.price)).scalar()
```

## Advanced Features

- Lazy vs eager loading
- Query optimization
- Relationship caching
- Cascade operations
- Validation with SQLAlchemy

## Future Enhancements

- [ ] Advanced query optimization
- [ ] Database performance tuning
- [ ] Migration versioning
- [ ] Data replication
- [ ] Backup and recovery strategies
- [ ] Connection pooling
- [ ] Query result caching

## Troubleshooting

### Common Issues

**Database Connection Error**
- Verify database credentials in configuration
- Ensure database service is running
- Check SQLAlchemy connection string format

**Migration Issues**
- Reset database with `python create_db.py`
- Check SQLAlchemy version compatibility
- Review migration scripts

**Query Issues**
- Check join conditions
- Verify filter syntax
- Use `.all()` or `.first()` appropriately

## Performance Optimization

- Use indexes on frequently queried columns
- Optimize N+1 query problems
- Use pagination for large datasets
- Cache results when appropriate
- Use connection pooling

## Resources

- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [SQL Tutorial](https://www.w3schools.com/sql/)
- [Database Design Principles](https://en.wikipedia.org/wiki/Database_design)
- [ORM Best Practices](https://www.fullstackpython.com/object-relational-mapping-orm.html)

## License

This project is provided as-is for educational purposes.

## Author

Created by Darian Prellwitz

---

**Last Updated:** May 2026
