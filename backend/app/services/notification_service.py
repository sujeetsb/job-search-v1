import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, Any, List, Optional
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from app.core.config import settings

class NotificationService:
    def __init__(self):
        self.smtp_host = settings.SMTP_HOST
        self.smtp_port = settings.SMTP_PORT
        self.smtp_user = settings.SMTP_USER
        self.smtp_password = settings.SMTP_PASSWORD
        self.sendgrid_api_key = settings.SENDGRID_API_KEY

    async def send_email(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        text_content: Optional[str] = None
    ) -> bool:
        """Send email notification"""
        try:
            if self.sendgrid_api_key:
                return await self._send_via_sendgrid(to_email, subject, html_content, text_content)
            elif self.smtp_host:
                return await self._send_via_smtp(to_email, subject, html_content, text_content)
            else:
                print("No email service configured")
                return False
        except Exception as e:
            print(f"Error sending email: {e}")
            return False

    async def _send_via_sendgrid(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        text_content: Optional[str]
    ) -> bool:
        """Send email via SendGrid"""
        try:
            message = Mail(
                from_email="noreply@jobsearch.com",
                to_emails=to_email,
                subject=subject,
                html_content=html_content
            )
            
            if text_content:
                message.plain_text_content = text_content
            
            sg = SendGridAPIClient(api_key=self.sendgrid_api_key)
            response = sg.send(message)
            
            return response.status_code == 202
            
        except Exception as e:
            print(f"SendGrid error: {e}")
            return False

    async def _send_via_smtp(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        text_content: Optional[str]
    ) -> bool:
        """Send email via SMTP"""
        try:
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = self.smtp_user
            msg['To'] = to_email
            
            if text_content:
                text_part = MIMEText(text_content, 'plain')
                msg.attach(text_part)
            
            html_part = MIMEText(html_content, 'html')
            msg.attach(html_part)
            
            server = smtplib.SMTP(self.smtp_host, self.smtp_port)
            server.starttls()
            server.login(self.smtp_user, self.smtp_password)
            server.send_message(msg)
            server.quit()
            
            return True
            
        except Exception as e:
            print(f"SMTP error: {e}")
            return False

    async def send_job_match_notification(
        self,
        user_email: str,
        user_name: str,
        job_title: str,
        company: str,
        match_reasons: List[str],
        job_url: str
    ) -> bool:
        """Send job match notification"""
        subject = f"New Job Match: {job_title} at {company}"
        
        html_content = f"""
        <html>
        <body>
            <h2>New Job Match Found!</h2>
            <p>Hi {user_name},</p>
            <p>We found a new job that matches your profile:</p>
            
            <div style="background-color: #f5f5f5; padding: 20px; margin: 20px 0; border-radius: 5px;">
                <h3>{job_title}</h3>
                <p><strong>Company:</strong> {company}</p>
                <p><strong>Why it matches:</strong></p>
                <ul>
                    {''.join([f'<li>{reason}</li>' for reason in match_reasons])}
                </ul>
                <p><a href="{job_url}" style="background-color: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">View Job</a></p>
            </div>
            
            <p>Best regards,<br>Job Search Team</p>
        </body>
        </html>
        """
        
        text_content = f"""
        New Job Match Found!
        
        Hi {user_name},
        
        We found a new job that matches your profile:
        
        {job_title} at {company}
        
        Why it matches:
        {chr(10).join([f'- {reason}' for reason in match_reasons])}
        
        View job: {job_url}
        
        Best regards,
        Job Search Team
        """
        
        return await self.send_email(user_email, subject, html_content, text_content)

    async def send_application_status_notification(
        self,
        user_email: str,
        user_name: str,
        job_title: str,
        company: str,
        status: str,
        application_url: Optional[str] = None
    ) -> bool:
        """Send application status notification"""
        subject = f"Application Update: {job_title} at {company}"
        
        status_messages = {
            "applied": "Your application has been submitted successfully.",
            "reviewed": "Your application is being reviewed by the employer.",
            "interviewed": "You have been selected for an interview!",
            "rejected": "Unfortunately, your application was not selected this time.",
            "accepted": "Congratulations! You have been selected for this position!"
        }
        
        status_message = status_messages.get(status, f"Your application status has been updated to: {status}")
        
        html_content = f"""
        <html>
        <body>
            <h2>Application Status Update</h2>
            <p>Hi {user_name},</p>
            <p>{status_message}</p>
            
            <div style="background-color: #f5f5f5; padding: 20px; margin: 20px 0; border-radius: 5px;">
                <h3>{job_title}</h3>
                <p><strong>Company:</strong> {company}</p>
                <p><strong>Status:</strong> {status.title()}</p>
                {f'<p><a href="{application_url}" style="background-color: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">View Application</a></p>' if application_url else ''}
            </div>
            
            <p>Best regards,<br>Job Search Team</p>
        </body>
        </html>
        """
        
        text_content = f"""
        Application Status Update
        
        Hi {user_name},
        
        {status_message}
        
        {job_title} at {company}
        Status: {status.title()}
        {f'View application: {application_url}' if application_url else ''}
        
        Best regards,
        Job Search Team
        """
        
        return await self.send_email(user_email, subject, html_content, text_content)

    async def send_daily_job_digest(
        self,
        user_email: str,
        user_name: str,
        jobs: List[Dict[str, Any]]
    ) -> bool:
        """Send daily job digest"""
        if not jobs:
            return True
        
        subject = f"Daily Job Digest - {len(jobs)} new jobs found"
        
        jobs_html = ""
        for job in jobs[:10]:  # Limit to 10 jobs
            jobs_html += f"""
            <div style="border: 1px solid #ddd; padding: 15px; margin: 10px 0; border-radius: 5px;">
                <h4>{job.get('title', 'N/A')}</h4>
                <p><strong>Company:</strong> {job.get('company', 'N/A')}</p>
                <p><strong>Location:</strong> {job.get('location', 'N/A')}</p>
                <p><a href="{job.get('url', '#')}" style="color: #007bff;">View Job</a></p>
            </div>
            """
        
        html_content = f"""
        <html>
        <body>
            <h2>Daily Job Digest</h2>
            <p>Hi {user_name},</p>
            <p>Here are the latest job opportunities that match your profile:</p>
            
            {jobs_html}
            
            <p><a href="https://your-app.com/dashboard" style="background-color: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">View All Jobs</a></p>
            
            <p>Best regards,<br>Job Search Team</p>
        </body>
        </html>
        """
        
        text_content = f"""
        Daily Job Digest
        
        Hi {user_name},
        
        Here are the latest job opportunities that match your profile:
        
        {chr(10).join([f'- {job.get("title", "N/A")} at {job.get("company", "N/A")}' for job in jobs[:10]])}
        
        View all jobs: https://your-app.com/dashboard
        
        Best regards,
        Job Search Team
        """
        
        return await self.send_email(user_email, subject, html_content, text_content)
