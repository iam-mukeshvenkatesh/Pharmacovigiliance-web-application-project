import pdfplumber
import json
import pytesseract
from PIL import Image
import io
import re
from application.services.utils import generate_case_id
from application.nlp.bio_ner import extract_entities


def extract_text_from_pdf(file):

    if not file.filename.endswith('.pdf'):
       raise ValueError("File must be a PDF")

    try:

        file.file.seek(0)
        with pdfplumber.open(file.file) as pdf:

            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""

        return text

    except Exception as e:

        raise ValueError(f"PDF extraction failed: {str(e)}")


def extract_text_from_image(file):

    if not file.filename.lower().endswith(('.png', '.jpg', '.jpeg', '.tiff', '.bmp')):
       raise ValueError("File must be an image")

    try:

        file.file.seek(0)
        image = Image.open(file.file)
        text = pytesseract.image_to_string(image)
        return text

    except Exception as e:

        raise ValueError(f"Image OCR failed: {str(e)}")


def extract_text_from_json(file):

    if not file.filename.endswith('.json'):
       raise ValueError("File must be a JSON file")

    try:

        file.file.seek(0)
        json_bytes = file.file.read()
        parsed = json.loads(json_bytes)
        return json.dumps(parsed, indent=2)

    except Exception as e:

        raise ValueError(f"Invalid JSON uploaded: {str(e)}")


def extract_case_data(text):
    """
    Generates an AERCase schema-compliant dictionary
    """

    if not text or not isinstance(text, str) or not text.strip():
        raise ValueError("Input text must be a non-empty string")

    entities = extract_entities(text)

    chemicals = entities.get("CHEMICAL", [])
    diseases = entities.get("DISEASE", [])

    case_id = generate_case_id()

    patient = {
        "patient_id_value__v": case_id,
        "gender_value__v": "female",
        "dob_idate__v": "1990-01-01",
        "weight_value__v": 60.0,
        "weight_unit__v": "kg",
        "height_value__v": 160.0,
        "height_unit__v": "cm"
    }

    dosage = {
        "dose_number__v": 500,
        "dose_unit__v": "mg",
        "firstadmin_idate__v": "2024-06-01"
    }

    product = {
        "product_reported__v": chemicals[0] if chemicals else "Paracetamol",
        "drug_role__v": "Suspect",
        "case_product_dosage__v": [dosage]
    }

    adverse_event = {
        "event_reported__v": diseases[0] if diseases else "Headache",
        "event_country__v": "IN",
        "onset_idate__v": "2024-06-03"
    }

    return {
        "patient": patient,
        "products": [product],
        "adverse_events": [adverse_event]
    }


def process_file(upload_file):

    filename = upload_file.filename.lower()

    if filename.endswith(".pdf"):
        text = extract_text_from_pdf(upload_file)

    elif filename.endswith((".jpg", ".jpeg", ".png", ".tiff", ".bmp")):
        text = extract_text_from_image(upload_file)

    elif filename.endswith(".json"):
        text = extract_text_from_json(upload_file)

    elif filename.endswith(".txt"):
        try:

            upload_file.file.seek(0)
            text = upload_file.file.read().decode("utf-8")

        except Exception as e:

            raise ValueError(f"TXT file reading failed: {str(e)}")

    else:
        raise ValueError("Unsupported file format")

    structured_case = extract_case_data(text)

    return {
        "case_id": generate_case_id(),
        "case_data": structured_case
    }

