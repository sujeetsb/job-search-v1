from typing import Dict, Any, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import random

class AutoApplierService:
    def __init__(self):
        self.driver = None
        self.setup_driver()

    def setup_driver(self):
        """Setup Chrome driver with options"""
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in background
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            self.driver.implicitly_wait(10)
        except Exception as e:
            print(f"Error setting up Chrome driver: {e}")
            self.driver = None

    async def apply_to_job(
        self,
        job_url: str,
        user_info: Dict[str, Any],
        resume_path: str,
        cover_letter: Optional[str] = None
    ) -> Dict[str, Any]:
        """Apply to a job automatically"""
        if not self.driver:
            return {
                "success": False,
                "error": "Web driver not available",
                "message": "Auto-application failed"
            }
        
        try:
            # Navigate to job page
            self.driver.get(job_url)
            time.sleep(random.uniform(2, 4))  # Random delay
            
            # Determine job site and apply accordingly
            if "indeed.com" in job_url:
                return await self._apply_indeed_job(user_info, resume_path, cover_letter)
            elif "linkedin.com" in job_url:
                return await self._apply_linkedin_job(user_info, resume_path, cover_letter)
            elif "glassdoor.com" in job_url:
                return await self._apply_glassdoor_job(user_info, resume_path, cover_letter)
            else:
                return {
                    "success": False,
                    "error": "Unsupported job site",
                    "message": f"Cannot auto-apply to {job_url}"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Auto-application failed"
            }

    async def _apply_indeed_job(
        self,
        user_info: Dict[str, Any],
        resume_path: str,
        cover_letter: Optional[str]
    ) -> Dict[str, Any]:
        """Apply to Indeed job"""
        try:
            # Look for apply button
            apply_buttons = self.driver.find_elements(By.CSS_SELECTOR, 
                "button[data-testid='apply-button'], a[data-testid='apply-button'], button[aria-label*='Apply']")
            
            if not apply_buttons:
                return {
                    "success": False,
                    "error": "Apply button not found",
                    "message": "Could not find apply button on Indeed"
                }
            
            # Click apply button
            apply_buttons[0].click()
            time.sleep(2)
            
            # Fill out application form
            success = await self._fill_indeed_form(user_info, resume_path, cover_letter)
            
            if success:
                return {
                    "success": True,
                    "message": "Successfully applied to Indeed job"
                }
            else:
                return {
                    "success": False,
                    "error": "Form submission failed",
                    "message": "Could not complete Indeed application"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Indeed application failed"
            }

    async def _fill_indeed_form(
        self,
        user_info: Dict[str, Any],
        resume_path: str,
        cover_letter: Optional[str]
    ) -> bool:
        """Fill out Indeed application form"""
        try:
            # Fill name
            name_fields = self.driver.find_elements(By.CSS_SELECTOR, 
                "input[name*='name'], input[placeholder*='name'], input[id*='name']")
            for field in name_fields:
                if field.is_displayed() and field.is_enabled():
                    field.clear()
                    field.send_keys(user_info.get("name", ""))
                    break
            
            # Fill email
            email_fields = self.driver.find_elements(By.CSS_SELECTOR,
                "input[name*='email'], input[type='email'], input[placeholder*='email']")
            for field in email_fields:
                if field.is_displayed() and field.is_enabled():
                    field.clear()
                    field.send_keys(user_info.get("email", ""))
                    break
            
            # Fill phone
            phone_fields = self.driver.find_elements(By.CSS_SELECTOR,
                "input[name*='phone'], input[type='tel'], input[placeholder*='phone']")
            for field in phone_fields:
                if field.is_displayed() and field.is_enabled():
                    field.clear()
                    field.send_keys(user_info.get("phone", ""))
                    break
            
            # Upload resume
            resume_inputs = self.driver.find_elements(By.CSS_SELECTOR,
                "input[type='file'], input[accept*='pdf'], input[accept*='doc']")
            for input_field in resume_inputs:
                if input_field.is_displayed():
                    input_field.send_keys(resume_path)
                    break
            
            # Fill cover letter
            if cover_letter:
                cover_letter_fields = self.driver.find_elements(By.CSS_SELECTOR,
                    "textarea[name*='cover'], textarea[placeholder*='cover'], textarea[id*='cover']")
                for field in cover_letter_fields:
                    if field.is_displayed() and field.is_enabled():
                        field.clear()
                        field.send_keys(cover_letter)
                        break
            
            # Submit application
            submit_buttons = self.driver.find_elements(By.CSS_SELECTOR,
                "button[type='submit'], input[type='submit'], button[class*='submit']")
            for button in submit_buttons:
                if button.is_displayed() and button.is_enabled():
                    button.click()
                    time.sleep(3)
                    return True
            
            return False
            
        except Exception as e:
            print(f"Error filling Indeed form: {e}")
            return False

    async def _apply_linkedin_job(
        self,
        user_info: Dict[str, Any],
        resume_path: str,
        cover_letter: Optional[str]
    ) -> Dict[str, Any]:
        """Apply to LinkedIn job"""
        try:
            # LinkedIn requires authentication and has complex application flow
            # This is a simplified implementation
            
            apply_buttons = self.driver.find_elements(By.CSS_SELECTOR,
                "button[data-control-name='jobdetails_topcard_inapply'], button[class*='apply']")
            
            if not apply_buttons:
                return {
                    "success": False,
                    "error": "Apply button not found",
                    "message": "Could not find apply button on LinkedIn"
                }
            
            apply_buttons[0].click()
            time.sleep(2)
            
            # LinkedIn often redirects to external sites
            # This would need more sophisticated handling
            return {
                "success": False,
                "error": "LinkedIn application requires manual intervention",
                "message": "LinkedIn applications often require manual completion"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "LinkedIn application failed"
            }

    async def _apply_glassdoor_job(
        self,
        user_info: Dict[str, Any],
        resume_path: str,
        cover_letter: Optional[str]
    ) -> Dict[str, Any]:
        """Apply to Glassdoor job"""
        try:
            # Glassdoor often redirects to company websites
            # This is a simplified implementation
            
            apply_buttons = self.driver.find_elements(By.CSS_SELECTOR,
                "button[class*='apply'], a[class*='apply'], button[data-test='apply-button']")
            
            if not apply_buttons:
                return {
                    "success": False,
                    "error": "Apply button not found",
                    "message": "Could not find apply button on Glassdoor"
                }
            
            apply_buttons[0].click()
            time.sleep(2)
            
            # Glassdoor often redirects to external application sites
            return {
                "success": False,
                "error": "External application site",
                "message": "Glassdoor redirected to external application site"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Glassdoor application failed"
            }

    def close(self):
        """Close the web driver"""
        if self.driver:
            self.driver.quit()
            self.driver = None
