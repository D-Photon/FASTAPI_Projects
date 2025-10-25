WEEK1
Project 1: Getting Started with FastAPI  
Aim: To explore and understand the basic concepts of the FastAPI framework.
Areas Covered:
- Routes and API endpoints  
- HTTP Methods (GET, POST, PUT, DELETE)  
- Path Parameters and Query Parameters  
- Pydantic Models for Data Validation

DISCUSSION
In this project, I explored the foundational concepts of the Python FastAPI framework.
1.	Setup & Installation: 
   I began by installing FastAPI and Uvicorn, the ASGI web server that runs FastAPI apps.
2.	CRUD Operations:
   I implemented a simple CRUD (Create, Read, Update, Delete) system managing student biodata, each student record includes a name, age, and department, stored in JSON format.
3.	Pydantic Models:
I used Pydantic for data validation, ensuring the user input matched the defined structure before saving to memory.
4.	Routing & HTTP Methods:
   After initializing FastAPI with `app = FastAPI()`, I created routes such as:  
   - `/` — Returns all student records (GET)  
   - `/student/{id}`  Returns data for a specific student by ID (Path Parameter)  
   - `/get-student`  Searches for a student by name (Query Parameter)  
   - `/create-std`  Adds a new student (POST, with validation)  
   - `/student/{id}`  Updates a student (PUT, with validation)
   - ‘/remove_data/{id}’  Delete a student (DELETE)

KEY CONCEPTS LEARNED
-	Route:
  The path or URL that maps a client request to a function (e.g., `/students`).  
-	Path Parameter:  
  Defined directly in the route, used to access specific data by ID (e.g., `/student/1`).  
-	Query Parameter:
  Passed dynamically in the URL after a `?`, typically for searching or filtering  
  (e.g., `/get-student?name=Toyeeb`).  
-	Pydantic Model: 
  Used for defining and validating structured data with `BaseModel`.

HOW MY CODE WORKS
1. A landing page route (`/`) returns all students using the GET method.  
2. Another GET route (`/student/{id}`) retrieves a specific student by ID → Path Parameter.  
3. A GET route (`/get-student`) retrieves a student by name → Query Parameter.  
- Both accept user input but differ in how they’re structured in the URL.  
4. A POST route adds new students, using `Student(BaseModel)` to validate input.  
5. A PUT route updates student details, using optional fields for flexibility and `UpdateStudent(BaseModel)` to validate inpute.  
6. A DELETE route removes a student record by ID.

CHALLENGES ENCOUNTERED
1. Data Type Errors:  Faced validation issues due to incorrect endpoint setup.  
2. Syntax Confusion: Often used `=` instead of `:` in function parameters.  
3. Pydantic Confusion: Still exploring its deeper effect and role in FastAPI.  
4. Route Overlaps: Initially struggled to understand how FastAPI determines which route handles a request.  
5. Ongoing Learning: Open to feedback, explanations, and suggestions to improve both logic and structure.

MY REFLECTION
This project (93 lines of code) marks the beginning of my FastAPI journey, a significant step that reshaped how I think about APIs, data flow, and backend design. 
I’m more confident about working with routes, endpoints, and data models, and I’m excited for what comes next.
Author: Toyeeb Abdulazeez
