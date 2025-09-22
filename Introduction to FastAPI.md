# Virtual Environment

A virtual environment is an isolated Python environment that helps manage dependencies for your project.

### Creating a Virtual Environment
Use the following command to create a virtual environment:
```bash
python -m venv env_name
```

### Activating the Virtual Environment
To activate the virtual environment, use:
```bash
env_name\Scripts\activate
```

---

# Running the Application

To run the FastAPI application, use the following command:
```bash
uvicorn books:app --reload
```

### Explanation:
- **`uvicorn`**: A web server that works with FastAPI.
- **`books:app`**: 
  - `books` refers to the Python file where the FastAPI code is written.
  - `app` is the FastAPI instance created in the `books.py` file.
- **`--reload`**: Enables auto-reloading during development.

---

# Running in Development or Production Mode

You can decide the mode (development or production) using CLI commands:

### Development Mode:
```bash
fastapi dev books.py
```

### Production Mode:
```bash
fastapi run books.py
```

---

# Path Parameters

Path parameters are request parameters that are attached to the URL. They are typically used to retrieve information based on a specific location or identifier.

## Example: Basic Path Parameter
```python
@app.get("/books")
async def read_all_books():
    return BOOKS
```

**Request Example:**
```
127.0.0.1:8000/books/book_one
```
Instead of creating multiple functions for different books, you can use dynamic parameters:

## Example: Dynamic Path Parameter
```python
@app.get("/books/{dynamic_param}")
async def read_all_books(dynamic_param):
    return {"dynamic_param": dynamic_param}
```

## Important: Order of Path Parameters
When dealing with path parameters, the order of the routes matters. FastAPI processes routes in the order they are defined.

### Example: Incorrect Order
```python
@app.get("/books/{dynamic_param}")
async def read_all_books(dynamic_param):
    return {"dynamic_param": dynamic_param}

@app.get("books/mybook")
async def read_all_books():
    return {"book_title": "My Favorite Book"}
```

### Example: Correct Order
```python
@app.get("books/mybook")
async def read_all_books():
    return {"book_title": "My Favorite Book"}

@app.get("/books/{dynamic_param}")
async def read_all_books(dynamic_param):
    return {"dynamic_param": dynamic_param}
```

## Example: Matching a Specific Book Title
**Request Example:**
```
127.0.0.1:8000/books/title%20four
```

### Code:
```python
@app.get("/books/{book_title}")
def read_book(book_title: str):
    for book in BOOKS:
        if book.get("title").casefold() == book_title.casefold():
            return book
```


### Query Parameters

Query parameters are request parameters that are appended to the URL after a `?`. They are used to pass key-value pairs to the server.

#### Example: Basic Query Parameter
**Request Example:**
```
127.0.0.1:8000/books?category=math
```

**Code Example:**
```python
@app.get("/books")
async def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get("category").casefold() == category.casefold():
            books_to_return.append(book)

    return books_to_return
```

### Combining Query Parameters with Path Parameters
Query parameters can also be used in combination with path parameters.

**Request Example:**
```
127.0.0.1:8000/books/author%20four?category=science
```

```Python
@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    
    return books_to_return
```

### POST Request Method

The POST method is used to create data. Unlike GET, POST can include a body with additional information.

#### Example: Creating a New Book
**Request Example:**
```
127.0.0.1:8000/books/create_book
```
**Request Body:**
```json
{"title": "Title Eight", "author": "Author Two", "category": "math"}
```

**Code Example:**
```python
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
```
Here, the `new_book` variable will contain the data passed in the request body.

---

### PUT Request Method

The PUT method is used to update existing data. Like POST, PUT can include a body with additional information.

#### Example: Updating a Book
**Request Example:**
```
127.0.0.1:8000/books/update_book
```
**Request Body:**
```json
{"title": "Title Six", "author": "Author Two", "category": "science"}
```

**Code Example:**
```python
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == updated_book.get("title").casefold():
            BOOKS[i] = updated_book
```

---

### DELETE Request Method

The DELETE method is used to remove data.

#### Example: Deleting a Book
**Request Example:**
```
127.0.0.1:8000/books/delete_book/{book_title}
```

**Code Example:**
```python
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == book_title.casefold():
            BOOKS.pop(i)
            break
```