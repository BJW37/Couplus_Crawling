from abc import ABC, abstractmethod
from typing import Optional
from ..entities.crawling_session import CrawlingSession


class SessionRepository(ABC):
    """Abstract repository interface for crawling session management"""
    
    @abstractmethod
    def save_session(self, session: CrawlingSession) -> bool:
        """Save crawling session"""
        pass
    
    @abstractmethod
    def get_session(self, session_id: str) -> Optional[CrawlingSession]:
        """Retrieve crawling session by ID"""
        pass
    
    @abstractmethod
    def get_latest_session(self) -> Optional[CrawlingSession]:
        """Get the most recent crawling session"""
        pass
    
    @abstractmethod
    def update_session(self, session: CrawlingSession) -> bool:
        """Update existing session"""
        pass
    
    @abstractmethod
    def delete_session(self, session_id: str) -> bool:
        """Delete crawling session"""
        pass
    
    @abstractmethod
    def get_interrupted_sessions(self) -> list[CrawlingSession]:
        """Get all interrupted sessions"""
        pass 