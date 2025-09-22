# Project 2: Creating BOOK API Endpoints

### Overview
This project focuses on creating API endpoints for managing books. It will cover the following topics:

#### Continued Education Topics:
- GET, POST, PUT, DELETE Request Methods

#### New Topics:
- Data Validation
- Exception Handling
- Status Codes
- Swagger Configuration
- Python Request Objects

---

### Creating a New Book Class
We will create a `Book` class to represent book objects. This class will be used throughout the project.

#### Code Example:
```python
class Book:
    def __init__(self, id: int, title: str, author: str, description: str, rating: int):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
```

### Pydantic: Data Validation and Parsing

Pydantic is a Python library used for data modeling, data parsing, and efficient error handling. It is commonly used in FastAPI applications for data validation and handling incoming data.

#### Implementing Pydantic for Data Validation
To validate incoming data, we will create a separate request model using Pydantic. Each field in the model will have specific validation rules.

#### Code Example: Request Model
```python
from pydantic import BaseModel, Field

class BookRequest(BaseModel):
    id: int
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=5)
```
- **`BaseModel`**: The base class provided by Pydantic for creating models.
- **`Field`**: Used to define validation rules for each field.
  - `min_length` and `max_length` specify the allowed length for string fields.
  - `gt` (greater than) and `lt` (less than) specify the range for numeric fields.

#### Converting Pydantic Request to a Book Object
We will convert the Pydantic `BookRequest` model into a `Book` object. This is useful for integrating validated data into our application logic.

#### Code Example: Conversion in a POST Request
```python
@app.post("/create-book")
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.dict())
    BOOKS.append(new_book)
```
- **`book_request.dict()`**: Converts the Pydantic model into a dictionary.
- **`**` (double asterisk operator)**: Unpacks the dictionary into key-value pairs and passes them to the `Book` constructor.

In this example, the `new_book` variable is created by unpacking the validated data from `BookRequest` into the `Book` class. This ensures that only valid data is added to the `BOOKS` list.

### Handling ID and Optional Fields in Pydantic

#### Example: Validation Error
If we try to ingest the following data:
```json
{
    "rating": 0
}
```
Pydantic validation will throw an error because the `rating` field does not meet the validation criteria. This ensures that the schema is validated, and only correct input is accepted.

#### Incrementing IDs Automatically
To ensure that the `id` field increments chronologically (as a primary key), we can use a helper function to assign the `id` on the server side.

#### Code Example: Incrementing IDs
```python
def find_book_id(book: Book):
    if len(BOOKS) > 0:
        book.id = BOOKS[-1].id + 1
    else:
        book.id = 1

    return book

@app.post("/create-book")
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_id(new_book))
```
- **`find_book_id`**: Assigns an `id` to the new book based on the last book in the `BOOKS` list.
- **`model_dump`**: Converts the Pydantic model into a dictionary (Pydantic v2).

#### Making `id` Optional
If the `id` field is optional, we can modify the `BookRequest` model to reflect this.

#### Code Example: Optional ID
```python
from typing import Optional

class BookRequest(BaseModel):
    id: Optional[int] = None  # `None` is mandatory in Pydantic v2 for optional fields
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=1, lt=6)
```
- **`Optional[int]`**: Indicates that the `id` field is optional.
- **Validation Rules**: Ensure that other fields meet the specified criteria.

#### Pydantic Configuration for Swagger
Pydantic allows us to enhance Swagger documentation by providing examples in the schema.

#### Code Example: Model Configuration
```python
model_config = {
    "json_schema_extra": {
        "example": {
            "title": "A new book",
            "author": "Codingwithroby",
            "description": "A new description of a book",
            "rating": 5
        }
    }
}
```
- **`json_schema_extra`**: Adds extra metadata to the schema.
- **Example**: Provides a sample payload for Swagger documentation, making it more user-friendly.

### PUT Method: Updating a Book

The `PUT` method is used to update an existing book in the `BOOKS` list. The `BookRequest` model ensures that the incoming data is validated before updating.

#### Code Example: Updating a Book
```python
@app.put("/books/update_book")
async def update_book(book: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book
```
- **Logic**: The function iterates through the `BOOKS` list to find a book with a matching `id` and updates it with the new data.

#### Example: Update Request
**Request Body:**
```json
{
    "id": 100,
    "title": "Master Endpoints",
    "author": "codingwithroby",
    "description": "An awesome book!",
    "rating": 5
}
```
- Based on the above JSON still it'll show status code as 200 because here id will consider as None