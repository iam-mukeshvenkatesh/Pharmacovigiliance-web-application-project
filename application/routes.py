from fastapi import APIRouter, UploadFile, File, HTTPException
from application.services.extraction import process_file
from application.services.narrative import generate_narrative
from application.models.aer_schema import AERCase

router = APIRouter()

# In-memory store (will reset on server restart)
case_store = {}

@router.post("/upload")
async def upload_literature(file: UploadFile = File(...)):

    try:

        print(f"Received file: {file.filename}, content_type: {file.content_type}")
        result = process_file(file)

        case_id = result["case_id"]
        case_data = result["case_data"]

        case_store[case_id] = case_data
        print(f"Stored case_id: {case_id}")
        print(f"Current store: {list(case_store.keys())}")

        return {"case_id": case_id}

    except ValueError as ve:

        print("ValueError:", str(ve))
        raise HTTPException(status_code=400, detail=str(ve))

    except Exception as e:

        print("Internal Server Error:", str(e))
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")


@router.get("/case/{case_id}", response_model=AERCase)
async def get_case(case_id: str):

    print(f"Requested case_id: {case_id}")
    print(f"Available IDs: {list(case_store.keys())}")

    if case_id not in case_store:

        print(f"case ID not found: {case_id}")
        raise HTTPException(status_code=404, detail="Case not found")

    case_data = case_store[case_id]

    import json
    print("Raw case data:")
    print(json.dumps(case_data, indent=2))

    try:

        validated_case = AERCase(**case_data)
        return validated_case

    except Exception as e:

        print(f"Schema mismatch:", str(e))
        raise HTTPException(status_code=500, detail="Case data structure invalid")


@router.post("/narrative")
async def get_narrative(case: AERCase):

    try:

        narrative = generate_narrative(case.dict())
        print("Narrative generated successfully.")
        return {"narrative": narrative}

    except Exception as e:

        print(f"Narrative generation failed: {e}")
        raise HTTPException(status_code=500, detail=f"Narrative generation failed: {str(e)}")


@router.post("/validate")
async def validate_case(case_id: str, feedback: str):

    print(f"Feedback for {case_id}: {feedback}")
    return {"status": "received"}
