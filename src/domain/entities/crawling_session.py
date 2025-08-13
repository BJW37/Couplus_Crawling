from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class CrawlingSession:
    """Crawling session entity to track progress and resume functionality"""
    
    session_id: str
    start_time: datetime
    last_page: int
    total_pages: Optional[int]
    status: str  # 'running', 'completed', 'interrupted'
    file_path: str
    
    def __post_init__(self):
        """Validate required fields"""
        if not self.session_id or not self.file_path:
            raise ValueError("Session ID and file path are required")
        if self.last_page < 1:
            raise ValueError("Last page must be at least 1")
    
    def to_dict(self) -> dict:
        """Convert entity to dictionary for storage"""
        return {
            'session_id': self.session_id,
            'start_time': self.start_time.isoformat(),
            'last_page': self.last_page,
            'total_pages': self.total_pages,
            'status': self.status,
            'file_path': self.file_path
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'CrawlingSession':
        """Create entity from dictionary"""
        return cls(
            session_id=data['session_id'],
            start_time=datetime.fromisoformat(data['start_time']),
            last_page=data['last_page'],
            total_pages=data.get('total_pages'),
            status=data['status'],
            file_path=data['file_path']
        )
    
    def update_progress(self, current_page: int, total_pages: Optional[int] = None):
        """Update crawling progress"""
        self.last_page = current_page
        if total_pages:
            self.total_pages = total_pages
    
    def mark_completed(self):
        """Mark session as completed"""
        self.status = 'completed'
    
    def mark_interrupted(self):
        """Mark session as interrupted"""
        self.status = 'interrupted' 