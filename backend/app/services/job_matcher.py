from typing import List, Dict, Any, Optional
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
from app.schemas.job import JobRecommendation

class JobMatcherService:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2)
        )

    async def get_job_recommendations(
        self,
        resume_data: Dict[str, Any],
        user_preferences: Dict[str, Any],
        jobs: List[Any]
    ) -> List[JobRecommendation]:
        """Get job recommendations based on resume and preferences"""
        recommendations = []
        
        # Extract features from resume
        resume_features = self._extract_resume_features(resume_data)
        
        for job in jobs:
            # Calculate match score
            match_score = self._calculate_match_score(resume_features, user_preferences, job)
            
            # Get match reasons
            match_reasons = self._get_match_reasons(resume_features, user_preferences, job)
            
            if match_score > 0.3:  # Only recommend jobs with decent match
                recommendation = JobRecommendation(
                    job=job,
                    match_reasons=match_reasons,
                    confidence_score=match_score
                )
                recommendations.append(recommendation)
        
        # Sort by confidence score
        recommendations.sort(key=lambda x: x.confidence_score, reverse=True)
        
        return recommendations

    def _extract_resume_features(self, resume_data: Dict[str, Any]) -> Dict[str, Any]:
        """Extract features from parsed resume data"""
        features = {
            "skills": resume_data.get("skills", []),
            "experience_years": resume_data.get("experience_years", 0),
            "education": resume_data.get("education", []),
            "previous_companies": resume_data.get("previous_companies", []),
            "certifications": resume_data.get("certifications", []),
            "languages": resume_data.get("languages", []),
            "summary": resume_data.get("summary", ""),
            "raw_text": resume_data.get("raw_text", "")
        }
        
        # Extract additional features
        features["all_text"] = " ".join([
            features["summary"],
            " ".join(features["skills"]),
            " ".join(features["education"]),
            " ".join(features["certifications"]),
            features["raw_text"]
        ])
        
        return features

    def _calculate_match_score(
        self,
        resume_features: Dict[str, Any],
        user_preferences: Dict[str, Any],
        job: Any
    ) -> float:
        """Calculate overall match score for a job"""
        scores = []
        
        # Skill match score
        skill_score = self._calculate_skill_match(resume_features["skills"], job)
        scores.append(skill_score * 0.4)  # 40% weight
        
        # Experience match score
        exp_score = self._calculate_experience_match(resume_features["experience_years"], job)
        scores.append(exp_score * 0.2)  # 20% weight
        
        # Location match score
        location_score = self._calculate_location_match(user_preferences, job)
        scores.append(location_score * 0.15)  # 15% weight
        
        # Salary match score
        salary_score = self._calculate_salary_match(user_preferences, job)
        scores.append(salary_score * 0.1)  # 10% weight
        
        # Text similarity score
        text_score = self._calculate_text_similarity(resume_features["all_text"], job)
        scores.append(text_score * 0.15)  # 15% weight
        
        return sum(scores)

    def _calculate_skill_match(self, resume_skills: List[str], job: Any) -> float:
        """Calculate skill match score"""
        if not resume_skills or not job.skills_required:
            return 0.0
        
        resume_skills_lower = [skill.lower() for skill in resume_skills]
        job_skills_lower = [skill.lower() for skill in job.skills_required]
        
        # Calculate intersection
        common_skills = set(resume_skills_lower) & set(job_skills_lower)
        
        if not job_skills_lower:
            return 0.0
        
        return len(common_skills) / len(job_skills_lower)

    def _calculate_experience_match(self, resume_experience: int, job: Any) -> float:
        """Calculate experience level match"""
        if not job.experience_level:
            return 0.5  # Neutral score if no experience level specified
        
        experience_mapping = {
            "entry": (0, 2),
            "junior": (1, 3),
            "mid": (2, 5),
            "senior": (4, 8),
            "lead": (6, 10),
            "principal": (8, 15)
        }
        
        if job.experience_level.lower() not in experience_mapping:
            return 0.5
        
        min_exp, max_exp = experience_mapping[job.experience_level.lower()]
        
        if resume_experience < min_exp:
            return 0.3  # Underqualified
        elif resume_experience <= max_exp:
            return 1.0  # Perfect match
        else:
            return 0.8  # Overqualified but still good

    def _calculate_location_match(self, user_preferences: Dict[str, Any], job: Any) -> float:
        """Calculate location match score"""
        if not user_preferences.get("locations") or not job.location:
            return 0.5  # Neutral if no location preferences or job location
        
        user_locations = [loc.lower() for loc in user_preferences["locations"]]
        job_location = job.location.lower()
        
        # Check for exact match
        for user_loc in user_locations:
            if user_loc in job_location or job_location in user_loc:
                return 1.0
        
        # Check for remote work preference
        if user_preferences.get("remote_only", False) and job.remote:
            return 1.0
        
        return 0.2  # Low score for location mismatch

    def _calculate_salary_match(self, user_preferences: Dict[str, Any], job: Any) -> float:
        """Calculate salary match score"""
        user_salary_min = user_preferences.get("salary_min")
        user_salary_max = user_preferences.get("salary_max")
        
        if not user_salary_min or not job.salary_min:
            return 0.5  # Neutral if no salary info
        
        job_salary_min = job.salary_min
        job_salary_max = job.salary_max or job_salary_min * 1.5
        
        # Check if job salary meets user expectations
        if job_salary_max >= user_salary_min:
            return 1.0
        elif job_salary_min >= user_salary_min * 0.8:
            return 0.7
        else:
            return 0.3

    def _calculate_text_similarity(self, resume_text: str, job: Any) -> float:
        """Calculate text similarity between resume and job description"""
        if not resume_text or not job.description:
            return 0.0
        
        try:
            # Combine job title, description, and requirements
            job_text = f"{job.title} {job.description} {job.requirements or ''}"
            
            # Vectorize texts
            texts = [resume_text, job_text]
            tfidf_matrix = self.vectorizer.fit_transform(texts)
            
            # Calculate cosine similarity
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            
            return float(similarity)
            
        except Exception as e:
            print(f"Error calculating text similarity: {e}")
            return 0.0

    def _get_match_reasons(
        self,
        resume_features: Dict[str, Any],
        user_preferences: Dict[str, Any],
        job: Any
    ) -> List[str]:
        """Get reasons why this job is a good match"""
        reasons = []
        
        # Skill match reasons
        if resume_features["skills"] and job.skills_required:
            common_skills = set([s.lower() for s in resume_features["skills"]]) & \
                          set([s.lower() for s in job.skills_required])
            if common_skills:
                reasons.append(f"Matches {len(common_skills)} required skills: {', '.join(list(common_skills)[:3])}")
        
        # Experience match reasons
        if resume_features["experience_years"] > 0:
            if job.experience_level:
                reasons.append(f"Experience level matches: {job.experience_level}")
        
        # Location match reasons
        if user_preferences.get("locations") and job.location:
            user_locations = [loc.lower() for loc in user_preferences["locations"]]
            if any(loc in job.location.lower() for loc in user_locations):
                reasons.append(f"Location preference match: {job.location}")
        
        # Remote work reasons
        if user_preferences.get("remote_only", False) and job.remote:
            reasons.append("Remote work available")
        
        # Company match reasons
        if resume_features["previous_companies"] and job.company:
            for company in resume_features["previous_companies"]:
                if company.lower() in job.company.lower() or job.company.lower() in company.lower():
                    reasons.append(f"Previous experience with similar company: {company}")
                    break
        
        return reasons[:5]  # Limit to top 5 reasons
