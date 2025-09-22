import os
import re
import json
from typing import Dict, List, Any

# Optional imports - will work without these heavy dependencies
try:
    import PyPDF2
    HAS_PDF_SUPPORT = True
except ImportError:
    HAS_PDF_SUPPORT = False

try:
    from docx import Document
    HAS_DOCX_SUPPORT = True
except ImportError:
    HAS_DOCX_SUPPORT = False

try:
    import spacy
    HAS_SPACY = True
except ImportError:
    HAS_SPACY = False

try:
    import nltk
    HAS_NLTK = True
except ImportError:
    HAS_NLTK = False

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

try:
    import pandas as pd
    HAS_PANDAS = True
except ImportError:
    HAS_PANDAS = False

class ResumeParserService:
    def __init__(self):
        # Download required NLTK data
        if HAS_NLTK:
            try:
                nltk.download('punkt', quiet=True)
                nltk.download('stopwords', quiet=True)
                nltk.download('averaged_perceptron_tagger', quiet=True)
            except:
                pass
        
        # Load spaCy model
        if HAS_SPACY:
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except OSError:
                # Fallback if model not available
                self.nlp = None
        else:
            self.nlp = None
        
        # Common skills database
        self.skills_db = [
            "python", "javascript", "java", "c++", "c#", "php", "ruby", "go", "rust",
            "react", "angular", "vue", "node.js", "express", "django", "flask", "fastapi",
            "sql", "postgresql", "mysql", "mongodb", "redis", "elasticsearch",
            "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "git",
            "machine learning", "ai", "data science", "pandas", "numpy", "tensorflow",
            "pytorch", "scikit-learn", "tableau", "power bi", "excel", "spreadsheet",
            "project management", "agile", "scrum", "leadership", "communication",
            "teamwork", "problem solving", "analytical thinking", "creativity"
        ]
        
        # Education keywords
        self.education_keywords = [
            "bachelor", "master", "phd", "doctorate", "degree", "diploma", "certificate",
            "university", "college", "institute", "school", "education", "graduated"
        ]
        
        # Experience keywords
        self.experience_keywords = [
            "experience", "worked", "years", "months", "internship", "job", "position",
            "role", "responsibilities", "achievements", "projects", "led", "managed"
        ]

    async def parse_resume(self, file_path: str) -> Dict[str, Any]:
        """Parse resume and extract structured data"""
        try:
            # Extract text from file
            text = self._extract_text(file_path)
            
            # Parse different sections
            parsed_data = {
                "skills": self._extract_skills(text),
                "experience_years": self._extract_experience_years(text),
                "education": self._extract_education(text),
                "previous_companies": self._extract_companies(text),
                "certifications": self._extract_certifications(text),
                "languages": self._extract_languages(text),
                "summary": self._extract_summary(text),
                "raw_text": text
            }
            
            return parsed_data
            
        except Exception as e:
            print(f"Error parsing resume: {e}")
            return {
                "skills": [],
                "experience_years": 0,
                "education": [],
                "previous_companies": [],
                "certifications": [],
                "languages": [],
                "summary": "",
                "raw_text": ""
            }

    def _extract_text(self, file_path: str) -> str:
        """Extract text from PDF or DOCX file"""
        file_extension = os.path.splitext(file_path)[1].lower()
        
        if file_extension == '.pdf':
            return self._extract_text_from_pdf(file_path)
        elif file_extension in ['.doc', '.docx']:
            return self._extract_text_from_docx(file_path)
        else:
            return ""

    def _extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        if not HAS_PDF_SUPPORT:
            print("PDF support not available - PyPDF2 not installed")
            return ""
            
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading PDF: {e}")
        return text

    def _extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX file"""
        if not HAS_DOCX_SUPPORT:
            print("DOCX support not available - python-docx not installed")
            return ""
            
        text = ""
        try:
            doc = Document(file_path)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        except Exception as e:
            print(f"Error reading DOCX: {e}")
        return text

    def _extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume text"""
        skills = []
        text_lower = text.lower()
        
        # Check against skills database
        for skill in self.skills_db:
            if skill.lower() in text_lower:
                skills.append(skill.title())
        
        # Use NLP to extract additional skills (if available)
        if self.nlp and HAS_SPACY:
            doc = self.nlp(text)
            for token in doc:
                if token.pos_ in ['NOUN', 'PROPN'] and len(token.text) > 2:
                    if any(keyword in token.text.lower() for keyword in ['skill', 'technology', 'tool', 'framework']):
                        skills.append(token.text.title())
        
        return list(set(skills))  # Remove duplicates

    def _extract_experience_years(self, text: str) -> int:
        """Extract years of experience from resume"""
        # Look for patterns like "5 years", "3+ years", etc.
        experience_patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'experience[:\s]*(\d+)\+?\s*years?',
            r'(\d+)\+?\s*years?\s*in\s*(?:the\s*)?(?:field|industry|profession)'
        ]
        
        max_years = 0
        for pattern in experience_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                try:
                    years = int(match)
                    max_years = max(max_years, years)
                except ValueError:
                    continue
        
        return max_years

    def _extract_education(self, text: str) -> List[str]:
        """Extract education information"""
        education = []
        lines = text.split('\n')
        
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in self.education_keywords):
                # Clean up the line
                clean_line = re.sub(r'\s+', ' ', line.strip())
                if len(clean_line) > 10:  # Filter out very short lines
                    education.append(clean_line)
        
        return education

    def _extract_companies(self, text: str) -> List[str]:
        """Extract previous companies from resume"""
        companies = []
        
        # Common company indicators
        company_indicators = [
            r'at\s+([A-Z][a-zA-Z\s&,.-]+)',
            r'([A-Z][a-zA-Z\s&,.-]+)\s+(?:Inc|LLC|Corp|Company|Ltd)',
            r'([A-Z][a-zA-Z\s&,.-]+)\s+(?:Inc\.|LLC\.|Corp\.|Company\.|Ltd\.)'
        ]
        
        for pattern in company_indicators:
            matches = re.findall(pattern, text)
            for match in matches:
                company = match.strip()
                if len(company) > 3 and len(company) < 50:  # Reasonable company name length
                    companies.append(company)
        
        return list(set(companies))

    def _extract_certifications(self, text: str) -> List[str]:
        """Extract certifications from resume"""
        certifications = []
        
        cert_keywords = [
            'certified', 'certification', 'certificate', 'license', 'credential',
            'aws', 'azure', 'gcp', 'pmp', 'scrum', 'agile', 'itil', 'cisco'
        ]
        
        lines = text.split('\n')
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in cert_keywords):
                clean_line = re.sub(r'\s+', ' ', line.strip())
                if len(clean_line) > 5:
                    certifications.append(clean_line)
        
        return certifications

    def _extract_languages(self, text: str) -> List[str]:
        """Extract languages from resume"""
        languages = []
        
        # Common programming and spoken languages
        language_keywords = [
            'english', 'spanish', 'french', 'german', 'chinese', 'japanese',
            'python', 'javascript', 'java', 'c++', 'c#', 'php', 'ruby'
        ]
        
        text_lower = text.lower()
        for lang in language_keywords:
            if lang in text_lower:
                languages.append(lang.title())
        
        return languages

    def _extract_summary(self, text: str) -> str:
        """Extract summary or objective from resume"""
        # Look for common summary/objective patterns
        summary_patterns = [
            r'(?:summary|objective|profile|about)[:\s]*(.+?)(?:\n\n|\n[A-Z]|\n\d)',
            r'(?:professional\s+)?(?:summary|objective|profile)[:\s]*(.+?)(?:\n\n|\n[A-Z]|\n\d)'
        ]
        
        for pattern in summary_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                summary = match.group(1).strip()
                if len(summary) > 20:  # Reasonable summary length
                    return summary[:500]  # Limit length
        
        return ""
