import os
import json
import logging
import zipfile
import xml.etree.ElementTree as ET
from pypdf import PdfReader
from openai import OpenAI

logger = logging.getLogger(__name__)

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from a PDF file."""
    text = ""
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        logger.error(f"PDF extraction failed: {e}")
        return ""

def extract_text_from_docx(file_path: str) -> str:
    """
    Extract text from a DOCX file using Python's built-in zipfile.
    This avoids needing the C-extension python-docx which can fail to install.
    """
    text = ""
    try:
        with zipfile.ZipFile(file_path) as docx:
            xml_content = docx.read('word/document.xml')
            tree = ET.fromstring(xml_content)
            
            # DOCX XML namespace
            WORD_NAMESPACE = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
            PARA = WORD_NAMESPACE + 'p'
            TEXT = WORD_NAMESPACE + 't'
            
            for paragraph in tree.iter(PARA):
                para_text = "".join(node.text for node in paragraph.iter(TEXT) if node.text)
                if para_text:
                    text += para_text + "\n"
        return text.strip()
    except Exception as e:
        logger.error(f"DOCX extraction failed: {e}")
        return ""

def analyze_resume_text(text: str) -> dict:
    """
    Send the resume text to an LLM to extract structured JSON.
    Uses OPENAI_API_KEY from the environment.
    """
    if not text:
        return {"error": "No text provided for analysis."}
        
    prompt = f"""
    You are an expert HR recruitment AI.
    Analyze the following resume text and extract the information exactly in the requested JSON structure.
    If a section is empty or missing, return an empty list or string.
    Do NOT return any markdown wrapping, ONLY output raw JSON.

    EXPECTED JSON SCHEMA:
    {{
      "summary": "Professional summary or objective",
      "skills": ["Skill 1", "Skill 2"],
      "education": ["Degree in Subject at University (Year)"],
      "experience": [
        {{
          "company": "Company Name",
          "role": "Job Title",
          "duration": "Start Date - End Date",
          "description": "Brief description of responsibilities"
        }}
      ],
      "projects": [
        {{
          "name": "Project Name",
          "description": "Project description",
          "technologies": ["Tech 1", "Tech 2"]
        }}
      ],
      "certifications": ["Certification 1", "Certification 2"]
    }}

    RESUME TEXT:
    {text}
    """

    openai_key = os.environ.get("OPENAI_API_KEY")

    try:
        # Prefer OpenAI if available
        if openai_key and len(openai_key) > 10 and not openai_key.startswith("sk-xxxx"):
            client = OpenAI(api_key=openai_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                response_format={ "type": "json_object" }
            )
            content = response.choices[0].message.content
            return json.loads(content)
            
        else:
            return {"error": "AI analysis is unavailable because no AI API key is configured."}

    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse AI JSON response: {e}")
        return {"error": "AI generated invalid JSON."}
    except Exception as e:
        logger.error(f"AI application error: {e}")
        return {"error": "An error occurred during AI analysis."}

