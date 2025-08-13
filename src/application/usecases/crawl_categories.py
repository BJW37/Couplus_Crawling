from typing import List, Optional
from ...domain.entities.product_category import ProductCategory
from ...domain.entities.crawling_session import CrawlingSession
from ...domain.repositories.category_repository import CategoryRepository
from ...domain.repositories.session_repository import SessionRepository
from ...domain.services.web_scraping_service import WebScrapingService
import uuid
from datetime import datetime


class CrawlCategoriesUseCase:
    """Use case for crawling product categories from Couplus website"""
    
    def __init__(
        self,
        category_repository: CategoryRepository,
        session_repository: SessionRepository,
        web_scraping_service: WebScrapingService
    ):
        self.category_repository = category_repository
        self.session_repository = session_repository
        self.web_scraping_service = web_scraping_service
    
    def execute(
        self,
        start_page: int = 1,
        max_pages: Optional[int] = None,
        resume_from_session: Optional[str] = None
    ) -> CrawlingSession:
        """Execute the crawling process"""
        
        # Setup web scraping session
        if not self.web_scraping_service.setup_session():
            raise RuntimeError("Failed to setup web scraping session")
        
        try:
            # Create or resume crawling session
            if resume_from_session:
                session = self._resume_session(resume_from_session)
            else:
                session = self._create_new_session(start_page)
            
            # Get total pages if not specified
            if not max_pages:
                max_pages = self.web_scraping_service.get_total_pages()
            
            # Start crawling from the specified page
            current_page = session.last_page
            while current_page <= max_pages:
                try:
                    # Add random delay to avoid detection
                    self.web_scraping_service.add_random_delay()
                    
                    # Scrape current page
                    categories = self.web_scraping_service.scrape_page(current_page)
                    
                    if categories:
                        # Save categories to repository
                        self.category_repository.save_categories(categories)
                        
                        # Update session progress
                        session.update_progress(current_page, max_pages)
                        self.session_repository.update_session(session)
                        
                        print(f"Successfully scraped page {current_page} - {len(categories)} categories found")
                    else:
                        print(f"No categories found on page {current_page}")
                    
                    current_page += 1
                    
                except Exception as e:
                    print(f"Error scraping page {current_page}: {str(e)}")
                    session.mark_interrupted()
                    self.session_repository.update_session(session)
                    raise
            
            # Mark session as completed
            session.mark_completed()
            self.session_repository.update_session(session)
            
            return session
            
        finally:
            # Cleanup web scraping session
            self.web_scraping_service.cleanup_session()
    
    def _create_new_session(self, start_page: int) -> CrawlingSession:
        """Create a new crawling session"""
        session_id = str(uuid.uuid4())
        file_path = f"couplus_categories_{session_id}.xlsx"
        
        session = CrawlingSession(
            session_id=session_id,
            start_time=datetime.now(),
            last_page=start_page - 1,  # Will be incremented to start_page in the loop
            total_pages=None,
            status='running',
            file_path=file_path
        )
        
        self.session_repository.save_session(session)
        return session
    
    def _resume_session(self, session_id: str) -> CrawlingSession:
        """Resume an existing crawling session"""
        session = self.session_repository.get_session(session_id)
        if not session:
            raise ValueError(f"Session {session_id} not found")
        
        if session.status == 'completed':
            raise ValueError(f"Session {session_id} is already completed")
        
        session.status = 'running'
        self.session_repository.update_session(session)
        
        print(f"Resuming session {session_id} from page {session.last_page + 1}")
        return session
    
    def get_crawling_progress(self, session_id: str) -> Optional[dict]:
        """Get current crawling progress for a session"""
        session = self.session_repository.get_session(session_id)
        if not session:
            return None
        
        return {
            'session_id': session.session_id,
            'status': session.status,
            'current_page': session.last_page,
            'total_pages': session.total_pages,
            'start_time': session.start_time.isoformat(),
            'file_path': session.file_path
        } 