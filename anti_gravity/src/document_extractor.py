"""
Document Intelligence Module for Medical Report Extraction
Extracts medical values from uploaded reports (PDF, images) and auto-fills form fields
"""

import re
import io
from typing import Dict, List, Tuple, Optional
import fitz  # PyMuPDF
from PIL import Image
import pytesseract
import cv2
import numpy as np

class MedicalReportExtractor:
    """Extract medical values from reports using OCR and pattern matching"""
    
    def __init__(self):
        """Initialize the extractor with medical value patterns"""
        
        # Define patterns for extracting medical values - EXACT UI FIELD NAMES
        self.patterns = {
            # Section 1: Patient Demographics
            'Patient Age': [
                r'patient\s+age[:\s]+(\d+)',
            ],
            
            # Section 2: Haematology Panel - EXACT UI labels
            'Test 1': [  # Internal model name for Haemoglobin
                r'h[ae]moglobin\s+level\s*\(g/dl\)[:\s]+(\d+\.?\d*)',
                r'haemoglobin\s+level\s*\(g/dl\)[:\s]+(\d+\.?\d*)',
                r'hemoglobin\s+level\s*\(g/dl\)[:\s]+(\d+\.?\d*)',
                r'test\s+1[:\s]+(\d+\.?\d*)',  # Fallback for old reports
            ],
            'Test 2': [  # Internal model name for WBC
                r'white\s+blood\s+cell\s+count\s*\(×10³/μl\)[:\s]+(\d+\.?\d*)',
                r'white\s+blood\s+cell\s+count\s*\(×103/μl\)[:\s]+(\d+\.?\d*)',
                r'test\s+2[:\s]+(\d+\.?\d*)',  # Fallback
            ],
            'Blood cell count (mcL)': [
                r'blood\s+cell\s+count\s*\(cells/μl\)[:\s]+([\d,]+)',
                r'blood\s+cell\s+count\s*\(mcl\)[:\s]+([\d,]+)',  # Fallback
            ],
            
            # Section 3: Metabolic & Enzyme Panel - EXACT UI labels
            'Test 3': [  # Internal model name
                r'lactate\s*/\s*pyruvate\s+ratio\s*\(mmol/l\)[:\s]+(\d+\.?\d*)',
                r'test\s+3[:\s]+(\d+\.?\d*)',  # Fallback
            ],
            'Test 4': [  # Internal model name
                r'lysosomal\s+enzyme\s+activity\s*\(nmol/min/ml\)[:\s]+(\d+\.?\d*)',
                r'test\s+4[:\s]+(\d+\.?\d*)',  # Fallback
            ],
            'Test 5': [  # Internal model name
                r'cftr\s+gene\s+mutation\s+score\s*\(index\s+0–1\)[:\s]+(\d+\.?\d*)',
                r'cftr\s+gene\s+mutation\s+score\s*\(index\s+0-1\)[:\s]+(\d+\.?\d*)',
                r'test\s+5[:\s]+(\d+\.?\d*)',  # Fallback
            ],
            
            # Section 5: Genetic & Family History - EXACT UI labels
            "Mother's age": [
                r"mother'?s?\s+age\s*\(years\)[:\s]+(\d+)",
                r"mother'?s?\s+age[:\s]+(\d+)",  # Fallback
            ],
            "Father's age": [
                r"father'?s?\s+age\s*\(years\)[:\s]+(\d+)",
                r"father'?s?\s+age[:\s]+(\d+)",  # Fallback
            ],
            "No. of previous abortion": [
                r'no\.\s+of\s+previous\s+abortions[:\s]+(\d+)',
                r'no\.\s+of\s+previous\s+abortion[:\s]+(\d+)',  # Fallback
            ],
            'White Blood cell count (thousand per microliter)': [
                r'extended\s+wbc\s+count\s*\(×10³/μl\)[:\s]+(\d+\.?\d*)',
                r'extended\s+wbc\s+count\s*\(×103/μl\)[:\s]+(\d+\.?\d*)',
                r'white\s+blood\s+cell\s+count\s*\(thousand\s+per\s+microliter\)[:\s]+(\d+\.?\d*)',  # Fallback
            ],
        }
        
        # Gender patterns
        self.gender_patterns = [
            r'gender[:\s]+(male|female|ambiguous)',
            r'sex[:\s]+(m|f|male|female)',
        ]
        
        # Categorical field patterns (for Yes/No, status fields, etc.) - EXACT UI FIELD NAMES
        self.categorical_patterns = {
            # Section 2: Haematology Panel
            'Blood test result': {
                'patterns': [
                    r'overall\s+blood\s+test\s+interpretation[:\s]+(normal|slightly\s+abnormal|abnormal|inconclusive)',
                    r'blood\s+test\s+result[:\s]+(normal|slightly\s+abnormal|abnormal|inconclusive)',  # Fallback
                ],
                'mapping': {
                    'normal': 'normal',
                    'slightly abnormal': 'slightly abnormal',
                    'abnormal': 'abnormal',
                    'inconclusive': 'inconclusive'
                }
            },
            
            # Section 4: Vital Signs & General Health - EXACT UI labels
            'Respiratory Rate (breaths/min)': {
                'patterns': [
                    r'respiratory\s+rate\s*\(breaths/min\)[:\s]+(normal\s*\(30-60\)|tachypnea|bradypnea)',
                    r'respiratory\s+rate[:\s]+(normal\s*\(30-60\)|tachypnea|bradypnea|normal)',  # PDF uses just "Respiratory Rate"
                ],
                'mapping': {
                    'normal (30-60)': 'Normal (30-60)',
                    'normal': 'Normal (30-60)',
                    'tachypnea': 'Tachypnea',
                    'bradypnea': 'Normal (30-60)'
                }
            },
            'Heart Rate (rates/min': {  # Note: no closing paren in dataset
                'patterns': [
                    r'heart\s+rate\s*\(rates/min[:\s]+(normal|tachycardia|bradycardia)',
                    r'heart\s+rate[:\s]+(normal|tachycardia|bradycardia)',  # PDF uses just "Heart Rate"
                ],
                'mapping': {
                    'normal': 'Normal',
                    'tachycardia': 'Tachycardia',
                    'bradycardia': 'Normal'
                }
            },
            'Status': {
                'patterns': [
                    r'patient\s+status[:\s]+(alive|deceased)',
                    r'status[:\s]+(alive|deceased)',  # Fallback
                ],
                'mapping': {'alive': 'Alive', 'deceased': 'Deceased'}
            },
            'Place of birth': {
                'patterns': [
                    r'place\s+of\s+birth[:\s]+(institute|home)',
                ],
                'mapping': {'institute': 'Institute', 'home': 'Home'}
            },
            'Folic acid': {
                'patterns': [
                    r'folic\s+acid\s+supplementation[:\s]+(yes|no|unknown)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No', 'unknown': 'Unknown'}
            },
            'IVF': {
                'patterns': [
                    r'ivf\s+conception[:\s]+(yes|no|unknown)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No', 'unknown': 'Unknown'}
            },
            'Parental consent': {
                'patterns': [
                    r'parental\s+consent\s+obtained[:\s]+(yes|no)',
                    r'parental\s+consent[:\s]+(yes|no)',  # Fallback
                ],
                'mapping': {'yes': 'Yes', 'no': 'No'}
            },
            'Follow-up': {
                'patterns': [
                    r'follow-up\s+priority[:\s]+(high|low)',
                ],
                'mapping': {'high': 'High', 'low': 'Low'}
            },
            'Birth defects': {
                'patterns': [
                    r'birth\s+defects[:\s]+(multiple|singular)',
                ],
                'mapping': {'multiple': 'Multiple', 'singular': 'Singular'}
            },
            
            # Section 5: Genetic & Family History - EXACT UI labels
            'Genes in mother\'s side': {
                'patterns': [
                    r'maternal\s+gene\s+mutation\s+detected[:\s]+(yes|no)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No'}
            },
            'Inherited from father': {
                'patterns': [
                    r'paternal\s+inheritance\s+confirmed[:\s]+(yes|no)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No'}
            },
            'Maternal gene': {
                'patterns': [
                    r'maternal\s+gene\s+type\s+identified[:\s]+(yes|no|not\s+applicable)',
                    r'maternal\s+gene\s+type[:\s]+([\w\s∆Δ\d]+?)(?:\n|family|paternal|$)',  # Fallback for free text
                ],
                'mapping': {'yes': 'Yes', 'no': 'No', 'not applicable': 'Not Applicable'}
            },
            'Paternal gene': {
                'patterns': [
                    r'paternal\s+gene\s+type\s+identified[:\s]+(yes|no|not\s+applicable)',
                    r'paternal\s+gene\s+type[:\s]+([\w\s∆Δ\d]+?)(?:\n|family|history|$)',  # Fallback for free text
                ],
                'mapping': {'yes': 'Yes', 'no': 'No', 'not applicable': 'Not Applicable'}
            },
            'History of anomalies in previous pregnancies': {
                'patterns': [
                    r'family\s+history\s+of\s+genetic\s+anomalies[:\s]+(yes|no)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No'}
            },
            'H/O serious maternal illness': {
                'patterns': [
                    r'history\s+of\s+serious\s+maternal\s+illness[:\s]+(yes|no)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No'}
            },
            'Genetic Disorder': {
                'patterns': [
                    r'genetic\s+disorder[:\s]+(mitochondrial\s+genetic\s+inheritance\s+disorders|single[\s-]?gene\s+inheritance\s+diseases|multifactorial\s+genetic\s+inheritance\s+disorders)',
                    r'genetic\s+disorder\s+category[:\s]+([\w\s-]+)(?:\n|$)',  # Fallback
                ],
                'mapping': None  # Free text
            },
            'Folic acid details (peri-conceptional)': {
                'patterns': [
                    r'folic\s+acid\s+supplementation\s*\(peri-conceptional\)[:\s]+(yes|no)',
                    r'folic\s+acid\s+details\s*\(peri-conceptional\)[:\s]+(yes|no)',  # Fallback
                ],
                'mapping': {'yes': 'Yes', 'no': 'No'}
            },
            'H/O radiation exposure (x-ray)': {
                'patterns': [
                    r'h/o\s+radiation\s+exposure\s*\(x-ray\)[:\s]+(yes|no|not\s+applicable)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No', 'not applicable': 'Not applicable'}
            },
            'H/O substance abuse': {
                'patterns': [
                    r'h/o\s+substance\s+abuse[:\s]+(yes|no|not\s+applicable)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No', 'not applicable': 'Not applicable'}
            },
            'Birth asphyxia': {
                'patterns': [
                    r'birth\s+asphyxia[:\s]+(yes|no|no\s+record)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No', 'no record': 'No record'}
            },
            'Autopsy shows birth defect (if applicable)': {
                'patterns': [
                    r'autopsy\s+shows\s+birth\s+defect[:\s]+(yes|no|not\s+applicable)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No', 'not applicable': 'Not applicable'}
            },
            'Assisted conception IVF/ART': {
                'patterns': [
                    r'assisted\s+conception\s*\(ivf/art\)[:\s]+(yes|no)',
                ],
                'mapping': {'yes': 'Yes', 'no': 'No'}
            },
        }
        
        # Symptom severity keywords - EXACT UI labels
        # These should only match in the symptom assessment section
        self.symptom_keywords = {
            'Symptom 1': ['muscle weakness / hypotonia', 'muscle weakness', 'hypotonia'],
            'Symptom 2': ['developmental delay', 'development'],
            'Symptom 3': ['seizure history', 'seizure'],
            'Symptom 4': ['respiratory difficulty'],  # FIXED: Only match "respiratory difficulty", not "respiratory rate"
            'Symptom 5': ['chronic fatigue / exercise intolerance', 'chronic fatigue', 'exercise intolerance', 'fatigue'],
        }
        
    def extract_from_file(self, file_bytes: bytes, filename: str) -> Tuple[Dict, str, float]:
        """
        Extract medical values from uploaded file
        
        Args:
            file_bytes: File content as bytes
            filename: Name of the uploaded file
            
        Returns:
            Tuple of (extracted_values dict, extracted_text, confidence_score)
        """
        # Determine file type
        file_ext = filename.lower().split('.')[-1]
        
        if file_ext == 'pdf':
            text = self._extract_text_from_pdf(file_bytes)
        elif file_ext in ['jpg', 'jpeg', 'png', 'bmp', 'tiff']:
            text = self._extract_text_from_image(file_bytes)
        elif file_ext == 'txt':
            # Support plain text files for testing
            text = file_bytes.decode('utf-8', errors='ignore').lower()
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
        
        # Extract values from text
        extracted_values = self._parse_medical_values(text)
        
        # Calculate confidence score
        confidence = self._calculate_confidence(extracted_values, text)
        
        return extracted_values, text, confidence
    
    def _extract_text_from_pdf(self, pdf_bytes: bytes) -> str:
        """Extract text from PDF using PyMuPDF"""
        try:
            # Open PDF from bytes
            pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")
            text = ""
            
            # Extract text from all pages
            for page_num in range(pdf_document.page_count):
                page = pdf_document[page_num]
                text += page.get_text()
            
            pdf_document.close()
            
            # If no text found, try OCR on images
            if len(text.strip()) < 50:
                text = self._ocr_pdf_pages(pdf_bytes)
            
            return text.lower()
        except Exception as e:
            print(f"PDF extraction error: {e}")
            return ""
    
    def _ocr_pdf_pages(self, pdf_bytes: bytes) -> str:
        """OCR PDF pages when text extraction fails"""
        try:
            pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")
            text = ""
            
            for page_num in range(pdf_document.page_count):
                page = pdf_document[page_num]
                # Render page to image
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x zoom for better OCR
                img_bytes = pix.tobytes("png")
                
                # OCR the image
                page_text = self._extract_text_from_image(img_bytes)
                text += page_text + "\n"
            
            pdf_document.close()
            return text.lower()
        except Exception as e:
            print(f"PDF OCR error: {e}")
            return ""
    
    def _extract_text_from_image(self, image_bytes: bytes) -> str:
        """Extract text from image using Tesseract OCR"""
        try:
            # Convert bytes to PIL Image
            image = Image.open(io.BytesIO(image_bytes))
            
            # Convert to numpy array for OpenCV
            img_array = np.array(image)
            
            # Preprocess image for better OCR
            if len(img_array.shape) == 3:
                gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = img_array
            
            # Apply thresholding to improve OCR
            _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            
            # Perform OCR
            text = pytesseract.image_to_string(thresh)
            
            return text.lower()
        except Exception as e:
            print(f"Image OCR error: {e}")
            # Fallback: try without preprocessing
            try:
                image = Image.open(io.BytesIO(image_bytes))
                text = pytesseract.image_to_string(image)
                return text.lower()
            except:
                return ""
    
    def _parse_medical_values(self, text: str) -> Dict:
        """Parse medical values from extracted text using regex patterns"""
        extracted = {}
        
        # Extract numeric values
        for field_name, patterns in self.patterns.items():
            for pattern in patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    try:
                        value_str = match.group(1).replace(',', '')  # Remove commas from numbers
                        value = float(value_str)
                        extracted[field_name] = value
                        break  # Found value, move to next field
                    except (ValueError, IndexError):
                        continue
        
        # Extract gender
        for pattern in self.gender_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                gender_value = match.group(1).lower()
                if gender_value in ['m', 'male']:
                    extracted['Gender'] = 'Male'
                elif gender_value in ['f', 'female']:
                    extracted['Gender'] = 'Female'
                elif gender_value == 'ambiguous':
                    extracted['Gender'] = 'Ambiguous'
                break
        
        # Extract categorical fields
        for field_name, config in self.categorical_patterns.items():
            for pattern in config['patterns']:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    value = match.group(1).strip().lower()
                    
                    # Apply mapping if available
                    if config['mapping']:
                        mapped_value = config['mapping'].get(value)
                        if mapped_value:
                            extracted[field_name] = mapped_value
                    else:
                        # Free text field - special handling for Genetic Disorder
                        if field_name == 'Genetic Disorder':
                            # Normalize to match form options exactly
                            value_lower = match.group(1).strip().lower()
                            if 'mitochondrial' in value_lower:
                                extracted[field_name] = 'Mitochondrial genetic inheritance disorders'
                            elif 'single-gene' in value_lower or 'single gene' in value_lower:
                                extracted[field_name] = 'Single-gene inheritance diseases'
                            elif 'multifactorial' in value_lower:
                                extracted[field_name] = 'Multifactorial genetic inheritance disorders'
                            else:
                                # Default to first option if unclear
                                extracted[field_name] = 'Mitochondrial genetic inheritance disorders'
                        else:
                            # Other free text fields - capitalize first letter
                            extracted[field_name] = match.group(1).strip()
                    break
        
        # Detect symptoms based on keywords
        for symptom_name, keywords in self.symptom_keywords.items():
            max_severity = 0.0
            symptom_found = False
            for keyword in keywords:
                # Case-insensitive search
                if keyword.lower() in text.lower():
                    symptom_found = True
                    # Check for severity indicators (check all occurrences)
                    severity = self._detect_severity_all_occurrences(text.lower(), keyword.lower())
                    max_severity = max(max_severity, severity)
            # Always add symptom if found, even if severity is 0.0 (not present)
            if symptom_found:
                extracted[symptom_name] = max_severity
        
        return extracted
    
    def _detect_severity_all_occurrences(self, text: str, keyword: str) -> float:
        """Detect symptom severity by checking ALL occurrences of keyword"""
        max_severity = 0.0
        pos = 0
        
        # Find all occurrences of the keyword
        while True:
            keyword_pos = text.find(keyword, pos)
            if keyword_pos == -1:
                break
            
            # Get surrounding text (50 chars before, 100 chars after - focus on text AFTER keyword)
            start = max(0, keyword_pos - 50)
            end = min(len(text), keyword_pos + 100)
            context = text[start:end].lower()
            
            # Check for explicit "not present" / "normal" / "no" phrases first (highest priority)
            # Only check for negation of THIS specific symptom
            negation_phrases = [
                'not present', 'not reported', 'not observed',
                'age-appropriate', 'normal breathing', 'no fatigue',
                'no ' + keyword.lower(),  # e.g., "no respiratory difficulty"
                'absent', 'none reported', 'within normal'
            ]
            
            is_negated = any(phrase in context for phrase in negation_phrases)
            
            if is_negated:
                # This occurrence is explicitly negative, but keep checking other occurrences
                pos = keyword_pos + 1
                continue
            
            # Severity indicators - check for specific patterns (order matters: most severe first)
            severity = 0.0
            
            # Severe (1.0)
            if any(word in context for word in [
                'severe', 'critical', 'acute', 'extreme', 'drug-resistant', 
                'frequent', 'ventilator', 'o2 dependent', 'oxygen dependent', 
                'non-functional', 'bedridden', 'life-threatening', 'non-verbal',
                'immobile', 'unable to perform'
            ]):
                severity = 1.0
            # Moderate (0.66) - expanded patterns
            elif any(word in context for word in [
                'moderate', 'significant', 'recurring', 'controlled with medication', 
                'requires clinical intervention', 'affects daily', 'chronic', 
                'persistent', 'recurrent', '2 or more milestones', 'limits school',
                'limits work'
            ]):
                severity = 0.66
            # Mild (0.33)
            elif any(word in context for word in [
                'mild', 'slight', 'minor', 'occasional', 'single episode', 
                'noticeable but functional', 'manageable', 'slightly behind',
                'tires faster', 'shortness of breath'
            ]):
                severity = 0.33
            # If symptom keyword is present but no severity specified, assume moderate
            elif any(word in context for word in [
                'present', 'observed', 'noted', 'reported', 'difficulty', 
                'infection', 'cough', 'problem', 'weakness', 'delay', 'seizure'
            ]):
                severity = 0.66
            # Default: if keyword found but no clear severity, assume mild
            else:
                severity = 0.33
            
            max_severity = max(max_severity, severity)
            pos = keyword_pos + 1
        
        return max_severity
    
    def _detect_severity(self, text: str, keyword: str) -> float:
        """Detect symptom severity from context"""
        # Find context around keyword
        keyword_pos = text.find(keyword)
        if keyword_pos == -1:
            return 0.0
        
        # Get surrounding text (150 chars before and after for better context)
        start = max(0, keyword_pos - 150)
        end = min(len(text), keyword_pos + 150)
        context = text[start:end]
        
        # Check for negation first (highest priority)
        if any(word in context for word in ['no ' + keyword, 'not ' + keyword, 'normal ' + keyword, 'absent', 'age-appropriate']):
            return 0.0
        
        # Severity indicators - check for specific patterns (order matters: most severe first)
        # Severe (1.0)
        if any(word in context for word in ['severe', 'critical', 'acute', 'extreme', 'drug-resistant', 'frequent', 'ventilator', 'o2 dependent', 'oxygen dependent', 'non-functional', 'bedridden', 'life-threatening']):
            return 1.0
        
        # Moderate (0.66) - expanded patterns
        if any(word in context for word in ['moderate', 'significant', 'recurring', 'controlled with medication', 'requires clinical intervention', 'affects daily', 'chronic', 'persistent', 'recurrent']):
            return 0.66
        
        # Mild (0.33)
        if any(word in context for word in ['mild', 'slight', 'minor', 'occasional', 'single episode', 'noticeable but functional', 'manageable']):
            return 0.33
        
        # If symptom keyword is present but no severity specified, assume moderate
        if any(word in context for word in ['present', 'observed', 'noted', 'reported', 'difficulty', 'infection', 'cough', 'problem']):
            return 0.66
        
        # Default: if keyword found but no clear severity, assume mild
        return 0.33
    
    def _calculate_confidence(self, extracted_values: Dict, text: str) -> float:
        """Calculate confidence score based on extraction quality"""
        if not extracted_values:
            return 0.0
        
        # Factors for confidence calculation
        num_extracted = len(extracted_values)
        text_length = len(text)
        
        # Base confidence on number of extracted fields
        base_confidence = min(num_extracted / 10.0, 1.0)  # Max at 10 fields
        
        # Boost if text is substantial
        if text_length > 200:
            base_confidence *= 1.1
        elif text_length < 50:
            base_confidence *= 0.5
        
        # Cap at 1.0
        return min(base_confidence, 1.0)
    
    def get_field_mapping(self) -> Dict[str, str]:
        """Return mapping of extracted fields to form fields"""
        return {
            'Test 1': 'Test 1',
            'Test 2': 'Test 2',
            'Test 3': 'Test 3',
            'Test 4': 'Test 4',
            'Test 5': 'Test 5',
            'Patient Age': 'Patient Age',
            'Gender': 'Gender',
            'Blood cell count (mcL)': 'Blood cell count (mcL)',
            'White Blood cell count (thousand per microliter)': 'White Blood cell count (thousand per microliter)',
            "Mother's age": "Mother's age",
            "Father's age": "Father's age",
            'No. of previous abortion': 'No. of previous abortion',
            'Blood test result': 'Blood test result',
            'Respiratory Rate (breaths/min)': 'Respiratory Rate (breaths/min)',
            'Heart Rate (rates/min': 'Heart Rate (rates/min',
            'Status': 'Status',
            'Place of birth': 'Place of birth',
            'Folic acid': 'Folic acid',
            'IVF': 'IVF',
            'Parental consent': 'Parental consent',
            'Follow-up': 'Follow-up',
            'Birth defects': 'Birth defects',
            "Genes in mother's side": "Genes in mother's side",
            'Inherited from father': 'Inherited from father',
            'Maternal gene': 'Maternal gene',
            'Paternal gene': 'Paternal gene',
            'History of anomalies in previous pregnancies': 'History of anomalies in previous pregnancies',
            'H/O serious maternal illness': 'H/O serious maternal illness',
            'Genetic Disorder': 'Genetic Disorder',
            'Folic acid details (peri-conceptional)': 'Folic acid details (peri-conceptional)',
            'H/O radiation exposure (x-ray)': 'H/O radiation exposure (x-ray)',
            'H/O substance abuse': 'H/O substance abuse',
            'Birth asphyxia': 'Birth asphyxia',
            'Autopsy shows birth defect (if applicable)': 'Autopsy shows birth defect (if applicable)',
            'Assisted conception IVF/ART': 'Assisted conception IVF/ART',
            'Symptom 1': 'Symptom 1',
            'Symptom 2': 'Symptom 2',
            'Symptom 3': 'Symptom 3',
            'Symptom 4': 'Symptom 4',
            'Symptom 5': 'Symptom 5',
        }


# Singleton instance
_extractor_instance = None

def get_extractor() -> MedicalReportExtractor:
    """Get or create singleton extractor instance"""
    global _extractor_instance
    if _extractor_instance is None:
        _extractor_instance = MedicalReportExtractor()
    return _extractor_instance
