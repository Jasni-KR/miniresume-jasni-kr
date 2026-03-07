**Mini Resume Collector Application**

A simple REST API built using FastAPI to collect and manage candidate resumes.
The application allows users to upload resumes, store candidate details in a SQLite database, filter candidates by skill, experience, and graduation year, retrieve candidates by ID, and delete candidates.

**Python Version**
Python 3.12

**Installation Steps**

1. Navigate into the project folder:
   cd miniresume-jasni-kr

2. Install dependencies:
   pip install -r requirements.txt

*Dependencies included:*

fastapi
uvicorn
python-multipart

**Run the Application**
python -m uvicorn main:app --reload

*The application will run at:*
http://127.0.0.1:8000

*Swagger documentation:*
http://127.0.0.1:8000/docs

---

**Database and File Storage**
1. Candidate data is stored in a SQLite database (resume.db).
2. Uploaded resumes are stored in the resumes/ folder.
3. These files are automatically created when the application runs.
4. They are ignored in .gitignore and therefore not uploaded to GitHub.


**API Endpoints**
### 1. Health Check
    GET /health

    Response:
{
  "status": "ok"
}

---

### 2. Create Candidate
    POST /candidate

Form Data Required:
- full_name
- dob
- contact_number
- contact_address
- education_qualification
- graduation_year
- years_of_experience
- skill_set
- resume (PDF/DOC/DOCX)

Example Response:
{
  "message": "candidate created successfully",
  "id": 1
}

---

### 3. List Candidates
    GET /candidates

Optional Query Parameters:
- skill
- experience
- graduation_year

Note: If no filters are provided, all candidates are returned.

Example Request:
GET /candidates?skill=Python&experience=3&graduation_year=2020

Example Response:
[
  {
    "id": 1,
    "full_name": "Jasni K R",
    "dob": "2003-09-04",
    "contact_number": "7364091276",
    "contact_address": "Kerala",
    "education_qualification": "BSc CS",
    "graduation_year": 2024,
    "years_of_experience": 2,
    "skill_set": "Python, Java, HTML, CSS",
    "resume": "JASNI_K_R_RESUME.pdf"
  }
]

---

### 4. Get Candidate by ID
    GET /candidates/{candidate_id}

Example Request:
GET /candidates/1

Example Response:
{
  "id": 1,
  "full_name": "Jasni K R",
  "dob": "2003-09-04",
  "contact_number": "7364091276",
  "contact_address": "Kerala",
  "education_qualification": "BSc CS",
  "graduation_year": 2024,
  "years_of_experience": 2,
  "skill_set": "Python, Java, HTML, CSS",
  "resume": "resumes/JASNI_K_R_RESUME.pdf"
}


---

### 5. Delete Candidate
    DELETE /candidates/{candidate_id}

Example Request:
DELETE /candidates/1

Example Response:
{
  "message": "Candidate deleted Successfully"
}

---