REST API Notes

Backend:
Backend is the server-side part of an application that handles logic, database operations, and APIs.

Server:
A server receives requests from clients, processes them, and returns responses.

API:
API (Application Programming Interface) allows two applications to communicate.

REST:
REST is an architecture style used to build web APIs.

HTTP Methods:

GET:
Retrieve data

POST:
Create new data

PUT:
Update complete data

PATCH:
Update partial data

DELETE:
Remove data


HTTP Status Codes:

200 - Success

201 - Created

400 - Bad Request

401 - Unauthorized

404 - Not Found

500 - Server Error


Request Response Cycle:

Client sends request
        ↓
Backend receives request
        ↓
Server processes data
        ↓
Response returned to client


JSON Example:

{
"name":"Nafih",
"role":"Developer"
}