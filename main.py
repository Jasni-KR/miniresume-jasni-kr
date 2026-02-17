
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from datetime import date
from typing import Optional

app = FastAPI()
candidates = []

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
    
    #Check file type
    allowed_extensions = ["pdf","doc","docx"]
    file_extension = resume.filename.split(".")[-1].lower()

    if file_extension not in allowed_extensions:
        raise HTTPException(status_code=400, detail="Only PDF, DOC, DOCX files are allowed")
    

    candidate_id = len(candidates)+1

    # Create candidate data
    candidate = {
        "id": candidate_id,
        "full_name": full_name,
        "dob": dob,
        "contact_number": contact_number,
        "contact_address": contact_address,
        "education_qualification": education_qualification,
        "graduation_year": graduation_year,
        "years_of_experience": years_of_experience,
        "skill_set": skill_set,
        "resume": resume.filename

    }
    candidates.append(candidate)

    return{
        "message": "candidate created successfully",
        "id": candidate_id
    }

# List all candidates with optional filters

@app.get("/candidates")
def list_candidate(
    skill: Optional[str]= None,
    experience: Optional[float] = None,
    graduation_year: Optional[int] = None
):
    
    filtered_candidate = []

    for candidate in candidates:

        # Check skill filter
        if skill is not None and skill not in candidate["skill_set"]:     
            continue

        # Check experience filter
        if experience is not None and candidate["years_of_experience"] != experience:   
            continue
        
        # Check graduation year filter
        if graduation_year is not None and candidate["graduation_year"] != graduation_year:   
            continue

        filtered_candidate.append(candidate)

    return filtered_candidate


# Get candidate by ID

@app.get("/candidates/{candidate_id}")
def get_candidate(candidate_id: int):

    for candidate in candidates:
        if candidate["id"] == candidate_id:
            return candidate
    
    raise HTTPException(status_code=404, detail="candidate not found")

#Delete candidate by ID

@app.delete("/candidates/{candidate_id}")
def delete_candidate(candidate_id: int):
    for candidate in candidates:
        if candidate["id"] == candidate_id:
            candidates.remove(candidate)
            return {"message": "Candidate deleted Successfully"}
        
    raise HTTPException(status_code=404, detail="Candidate not found")