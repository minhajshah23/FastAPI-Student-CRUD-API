# FastAPI Student CRUD API

A simple beginner-friendly FastAPI project for creating, reading, updating, and deleting student records using an in-memory Python list.

## Features

- Add a new student
- Get all students
- Get a student by ID
- Update a student by ID
- Delete a student by ID
- Basic validation using Pydantic

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn

## Project Structure

```bash
project/
├── main.py
└── README.md
```

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn

Install dependencies:

```bash
pip install fastapi uvicorn
```

## Run the Project

Start the server with:

```bash
uvicorn main:app --reload
```

Then open:

```bash
http://127.0.0.1:8000
```

## API Endpoints

### Home

**GET** `/`

Response:

```json
{
  "Message": "This is a home page"
}
```

### Add Student

**POST** `/setdata`

Request body:

```json
{
  "id": 1,
  "name": "Minhaj",
  "age": 23,
  "grade": "A"
}
```

### Get All Students

**GET** `/getdata`

### Get Student by ID

**GET** `/getdatabyid/{id}`

Example:

```bash
/getdatabyid/1
```

### Update Student by ID

**PUT** `/updatedatabyid/{id}`

Request body:

```json
{
  "id": 1,
  "name": "Minhaj Khan",
  "age": 24,
  "grade": "A+"
}
```

### Delete Student by ID

**DELETE** `/deletedatabyid/{id}`

## Validation

The `age` field is validated so that only values greater than 0 are accepted.

## Notes

- This project stores data in memory only.
- Data will be lost when the server stops.
- It is a good first project for learning FastAPI basics.

## Author

Minhaj Shah

