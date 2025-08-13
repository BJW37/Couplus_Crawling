from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities.product_category import ProductCategory


class WebScrapingService(ABC):
    """Abstract service interface for web scraping operations"""
    
    @abstractmethod
    def scrape_page(self, page_number: int) -> List[ProductCategory]:
        """Scrape product categories from a specific page"""
        pass
    
    @abstractmethod
    def get_total_pages(self) -> Optional[int]:
        """Get total number of pages available for scraping"""
        pass
    
    @abstractmethod
    def is_page_accessible(self, page_number: int) -> bool:
        """Check if a specific page is accessible"""
        pass
    
    @abstractmethod
    def setup_session(self) -> bool:
        """Setup web scraping session with anti-detection measures"""
        pass
    
    @abstractmethod
    def cleanup_session(self) -> None:
        """Cleanup web scraping session"""
        pass
    
    @abstractmethod
    def add_random_delay(self) -> None:
        """Add random delay to avoid detection"""
        pass 