
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from datetime import date
from typing import Optional
import sqlite3
import os

# create FastAPI app
app = FastAPI()

# Connect to SQLite database
conn = sqlite3.connect("resume.db", check_same_thread=False)
cursor = conn.cursor()

# folder to store uploaded resumes
UPLOAD_FOLDER = "resumes"

# create folder if it does not exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# create candidates table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT,
    dob TEXT,
    contact_number TEXT,
    contact_address TEXT,
    education_qualification TEXT,
    graduation_year INTEGER,
    years_of_experience REAL,
    skill_set TEXT,
    resume TEXT            
)              
""")

# helper function to convert database row (tuple) to dictionary
def row_to_candidate(row):
    return {
        "id": row[0],
        "full_name": row[1],
        "dob": row[2],
        "contact_number": row[3],
        "contact_address": row[4],
        "education_qualification": row[5],
        "graduation_year": row[6],
        "years_of_experience": row[7],
        "skill_set": row[8],
        "resume": row[9]
    }

# save table creation
conn.commit()


#Health check endpoint
@app.get("/health")
def health_check():
    return {"status":"ok"}

# Create new candidate
@app.post("/candidate")
def create_candidate(
    full_name: str = Form(...),
    dob: date = Form(...),
    contact_number: str = Form(...),
    contact_address: str = Form(...),
    education_qualification: str = Form(...),
    graduation_year: int = Form(...),
    years_of_experience: float = Form(...),
    skill_set: str = Form(...),
    resume: UploadFile = File(...)
):
    
    #Check allowed file type
    allowed_extensions = ["pdf","doc","docx"]
    file_extension = resume.filename.split(".")[-1].lower()

    if file_extension not in allowed_extensions:
        raise HTTPException(status_code=400, detail="Only PDF, DOC, DOCX files are allowed")
    
    # save uploaded file to resumes folder
    file_path = os.path.join(UPLOAD_FOLDER,resume.filename)
    with open(file_path, "wb") as f:
        f.write(resume.file.read())

    # insert candidate data into database
    cursor.execute("""
    INSERT INTO candidates
    (full_name, dob, contact_number, contact_address, education_qualification,graduation_year, years_of_experience, skill_set, resume)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        full_name,
        str(dob),
        contact_number,
        contact_address,
        education_qualification,
        graduation_year,
        years_of_experience,
        skill_set,
        file_path
    ))

    conn.commit()
    return {"message": "Candidate created successfully"}


# List all candidates with optional filters
@app.get("/candidates")
def list_candidates(
    skill: Optional[str]= None,
    experience: Optional[float] = None,
    graduation_year: Optional[int] = None
):
    
    cursor.execute("SELECT * FROM candidates")
    rows = cursor.fetchall()

    result = []

    for row in rows:

        # filter by skill
        if skill and skill not in row[8]:
            continue

        # filter by experience
        if experience is not None and row[7] != experience:
            continue
        
        # filter by graduation year
        if graduation_year is not None and row[6] != graduation_year:
            continue
        
        result.append(row_to_candidate(row))

    return result


# Get candidate by ID
@app.get("/candidates/{candidate_id}")
def get_candidate(candidate_id: int):

    cursor.execute("SELECT * FROM candidates WHERE id = ?", (candidate_id,))
    row = cursor.fetchone()

    if row:
        return row_to_candidate(row)
    
    raise HTTPException(status_code=404, detail="Candidate not found")


#Delete candidate by ID
@app.delete("/candidates/{candidate_id}")
def delete_candidate(candidate_id: int):
    
    cursor.execute("SELECT * FROM candidates WHERE id = ?", (candidate_id,))
    row = cursor.fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    cursor.execute("DELETE FROM candidates WHERE id = ?", (candidate_id,))
    conn.commit()

    return {"message": "Candidate deleted successfully"}
        