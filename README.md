Flask Twit REST API
==============

A simple REST API built with Flask that allows users to create, read, update, and delete short posts (called "twits").

----------------------------------------
Getting Started
----------------------------------------

1. Create and activate a virtual environment (Windows only):

python -m venv venv
venv\Scripts\activate

2. Install dependencies from requirements.txt:

pip install -r requirements.txt

3. Run the server:

python main.py

The API will be running at:
http://localhost:5000

----------------------------------------
API Endpoints
----------------------------------------

1. Health Check

Method: GET
URL: /ping
Response:
{
  "response": "API is on line"
}

----------------------------------------

2. Create a Twit

Method: POST
URL: /twit
Body (JSON):
{
  "body": "Hello world!",
  "author": "ProductStar"
}
Response:
{
  "status": "success"
}

----------------------------------------

3. Get All Twits

Method: GET
URL: /twit
Response:
{
  "twits": [
    {
      "id": 1,
      "body": "Hello world!",
      "author": "ProductStar"
    }
  ]
}

----------------------------------------

4. Get a Twit by ID

Method: GET
URL: /twit/<id>
Example: /twit/1
Response:
{
  "id": 1,
  "body": "Hello world!",
  "author": "ProductStar"
}
If not found:
{
  "error": "Twit not found"
}

----------------------------------------

5. Update a Twit

Method: PUT
URL: /twit/<id>
Body (JSON):
{
  "body": "Updated message",
  "author": "ProductStar"
}
Response:
{
  "status": "updated"
}
If not found:
{
  "error": "Twit not found"
}

----------------------------------------

6. Delete a Twit

Method: DELETE
URL: /twit/<id>
Response:
{
  "status": "deleted"
}
If not found:
{
  "error": "Twit not found"
}

----------------------------------------