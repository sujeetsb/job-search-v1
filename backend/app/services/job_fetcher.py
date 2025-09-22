import httpx
import asyncio
from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup
import re
from datetime import datetime
import json

class JobFetcherService:
    def __init__(self):
        self.session = httpx.AsyncClient(timeout=30.0)
        
    async def fetch_jobs(
        self, 
        sources: List[str], 
        keywords: List[str], 
        location: Optional[str] = None,
        max_pages: int = 5
    ) -> List[Dict[str, Any]]:
        """Fetch jobs from multiple sources"""
        all_jobs = []
        
        tasks = []
        for source in sources:
            if source == "indeed":
                tasks.append(self._fetch_indeed_jobs(keywords, location, max_pages))
            elif source == "linkedin":
                tasks.append(self._fetch_linkedin_jobs(keywords, location, max_pages))
            elif source == "glassdoor":
                tasks.append(self._fetch_glassdoor_jobs(keywords, location, max_pages))
        
        # Run all tasks concurrently
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for result in results:
            if isinstance(result, list):
                all_jobs.extend(result)
            elif isinstance(result, Exception):
                print(f"Error fetching jobs: {result}")
        
        # Remove duplicates based on title and company
        unique_jobs = []
        seen = set()
        for job in all_jobs:
            key = (job.get("title", "").lower(), job.get("company", "").lower())
            if key not in seen:
                seen.add(key)
                unique_jobs.append(job)
        
        return unique_jobs

    async def _fetch_indeed_jobs(
        self, 
        keywords: List[str], 
        location: Optional[str], 
        max_pages: int
    ) -> List[Dict[str, Any]]:
        """Fetch jobs from Indeed"""
        jobs = []
        
        try:
            for page in range(max_pages):
                start = page * 10
                query = "+".join(keywords)
                location_param = f"&l={location}" if location else ""
                
                url = f"https://www.indeed.com/jobs?q={query}{location_param}&start={start}"
                
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
                }
                
                response = await self.session.get(url, headers=headers)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    job_cards = soup.find_all('div', class_='job_seen_beacon')
                    
                    for card in job_cards:
                        job_data = self._parse_indeed_job(card)
                        if job_data:
                            jobs.append(job_data)
                
                # Rate limiting
                await asyncio.sleep(1)
                
        except Exception as e:
            print(f"Error fetching Indeed jobs: {e}")
        
        return jobs

    def _parse_indeed_job(self, card) -> Optional[Dict[str, Any]]:
        """Parse individual Indeed job card"""
        try:
            title_elem = card.find('h2', class_='jobTitle')
            company_elem = card.find('span', class_='companyName')
            location_elem = card.find('div', class_='companyLocation')
            salary_elem = card.find('div', class_='salary-snippet')
            description_elem = card.find('div', class_='job-snippet')
            
            if not title_elem or not company_elem:
                return None
            
            title = title_elem.get_text(strip=True)
            company = company_elem.get_text(strip=True)
            location = location_elem.get_text(strip=True) if location_elem else None
            salary = salary_elem.get_text(strip=True) if salary_elem else None
            description = description_elem.get_text(strip=True) if description_elem else None
            
            # Extract job URL
            link_elem = card.find('h2', class_='jobTitle').find('a')
            job_url = f"https://www.indeed.com{link_elem.get('href')}" if link_elem else None
            
            return {
                "title": title,
                "company": company,
                "location": location,
                "description": description,
                "salary_text": salary,
                "url": job_url,
                "source": "indeed",
                "source_id": f"indeed_{hash(title + company)}",
                "created_at": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            print(f"Error parsing Indeed job: {e}")
            return None

    async def _fetch_linkedin_jobs(
        self, 
        keywords: List[str], 
        location: Optional[str], 
        max_pages: int
    ) -> List[Dict[str, Any]]:
        """Fetch jobs from LinkedIn (simplified version)"""
        jobs = []
        
        try:
            # Note: LinkedIn requires authentication and has strict rate limiting
            # This is a simplified implementation
            query = "+".join(keywords)
            location_param = f"&location={location}" if location else ""
            
            url = f"https://www.linkedin.com/jobs/search/?keywords={query}{location_param}"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = await self.session.get(url, headers=headers)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                job_cards = soup.find_all('div', class_='job-search-card')
                
                for card in job_cards:
                    job_data = self._parse_linkedin_job(card)
                    if job_data:
                        jobs.append(job_data)
                        
        except Exception as e:
            print(f"Error fetching LinkedIn jobs: {e}")
        
        return jobs

    def _parse_linkedin_job(self, card) -> Optional[Dict[str, Any]]:
        """Parse individual LinkedIn job card"""
        try:
            title_elem = card.find('h3', class_='base-search-card__title')
            company_elem = card.find('h4', class_='base-search-card__subtitle')
            location_elem = card.find('span', class_='job-search-card__location')
            
            if not title_elem or not company_elem:
                return None
            
            title = title_elem.get_text(strip=True)
            company = company_elem.get_text(strip=True)
            location = location_elem.get_text(strip=True) if location_elem else None
            
            # Extract job URL
            link_elem = card.find('a', class_='base-card__full-link')
            job_url = link_elem.get('href') if link_elem else None
            
            return {
                "title": title,
                "company": company,
                "location": location,
                "source": "linkedin",
                "source_id": f"linkedin_{hash(title + company)}",
                "url": job_url,
                "created_at": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            print(f"Error parsing LinkedIn job: {e}")
            return None

    async def _fetch_glassdoor_jobs(
        self, 
        keywords: List[str], 
        location: Optional[str], 
        max_pages: int
    ) -> List[Dict[str, Any]]:
        """Fetch jobs from Glassdoor"""
        jobs = []
        
        try:
            query = "+".join(keywords)
            location_param = f"&locT=C&locId={location}" if location else ""
            
            for page in range(max_pages):
                url = f"https://www.glassdoor.com/Job/jobs.htm?sc.keyword={query}{location_param}&p={page + 1}"
                
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                }
                
                response = await self.session.get(url, headers=headers)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    job_cards = soup.find_all('div', class_='jobContainer')
                    
                    for card in job_cards:
                        job_data = self._parse_glassdoor_job(card)
                        if job_data:
                            jobs.append(job_data)
                
                await asyncio.sleep(1)
                
        except Exception as e:
            print(f"Error fetching Glassdoor jobs: {e}")
        
        return jobs

    def _parse_glassdoor_job(self, card) -> Optional[Dict[str, Any]]:
        """Parse individual Glassdoor job card"""
        try:
            title_elem = card.find('a', class_='jobLink')
            company_elem = card.find('div', class_='jobInfoItem')
            location_elem = card.find('span', class_='loc')
            
            if not title_elem:
                return None
            
            title = title_elem.get_text(strip=True)
            company = company_elem.get_text(strip=True) if company_elem else None
            location = location_elem.get_text(strip=True) if location_elem else None
            
            job_url = f"https://www.glassdoor.com{title_elem.get('href')}" if title_elem.get('href') else None
            
            return {
                "title": title,
                "company": company,
                "location": location,
                "source": "glassdoor",
                "source_id": f"glassdoor_{hash(title + (company or ''))}",
                "url": job_url,
                "created_at": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            print(f"Error parsing Glassdoor job: {e}")
            return None

    async def close(self):
        """Close the HTTP session"""
        await self.session.aclose()
