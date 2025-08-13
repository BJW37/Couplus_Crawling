import pytest
from datetime import datetime
from src.domain.entities.crawling_session import CrawlingSession


class TestCrawlingSession:
    """Unit tests for CrawlingSession entity"""
    
    def test_create_valid_crawling_session(self):
        """Test creating a valid CrawlingSession instance"""
        start_time = datetime.now()
        session = CrawlingSession(
            session_id="test-session-123",
            start_time=start_time,
            last_page=1,
            total_pages=10,
            status="running",
            file_path="./output/test.xlsx"
        )
        
        assert session.session_id == "test-session-123"
        assert session.start_time == start_time
        assert session.last_page == 1
        assert session.total_pages == 10
        assert session.status == "running"
        assert session.file_path == "./output/test.xlsx"
    
    def test_create_crawling_session_without_total_pages(self):
        """Test creating CrawlingSession without total_pages"""
        start_time = datetime.now()
        session = CrawlingSession(
            session_id="test-session-456",
            start_time=start_time,
            last_page=1,
            total_pages=None,
            status="running",
            file_path="./output/test.xlsx"
        )
        
        assert session.session_id == "test-session-456"
        assert session.start_time == start_time
        assert session.last_page == 1
        assert session.total_pages is None
        assert session.status == "running"
        assert session.file_path == "./output/test.xlsx"
    
    def test_create_crawling_session_missing_session_id(self):
        """Test creating CrawlingSession without session_id raises ValueError"""
        start_time = datetime.now()
        with pytest.raises(ValueError, match="Session ID and file path are required"):
            CrawlingSession(
                session_id="",
                start_time=start_time,
                last_page=1,
                total_pages=10,
                status="running",
                file_path="./output/test.xlsx"
            )
    
    def test_create_crawling_session_missing_file_path(self):
        """Test creating CrawlingSession without file_path raises ValueError"""
        start_time = datetime.now()
        with pytest.raises(ValueError, match="Session ID and file path are required"):
            CrawlingSession(
                session_id="test-session-123",
                start_time=start_time,
                last_page=1,
                total_pages=10,
                status="running",
                file_path=""
            )
    
    def test_create_crawling_session_invalid_last_page(self):
        """Test creating CrawlingSession with invalid last_page raises ValueError"""
        start_time = datetime.now()
        with pytest.raises(ValueError, match="Last page must be at least 1"):
            CrawlingSession(
                session_id="test-session-123",
                start_time=start_time,
                last_page=0,
                total_pages=10,
                status="running",
                file_path="./output/test.xlsx"
            )
    
    def test_to_dict(self):
        """Test converting CrawlingSession to dictionary"""
        start_time = datetime(2024, 1, 1, 12, 0, 0)
        session = CrawlingSession(
            session_id="test-session-123",
            start_time=start_time,
            last_page=5,
            total_pages=20,
            status="running",
            file_path="./output/test.xlsx"
        )
        
        result = session.to_dict()
        
        expected = {
            'session_id': "test-session-123",
            'start_time': "2024-01-01T12:00:00",
            'last_page': 5,
            'total_pages': 20,
            'status': "running",
            'file_path': "./output/test.xlsx"
        }
        
        assert result == expected
    
    def test_from_dict(self):
        """Test creating CrawlingSession from dictionary"""
        data = {
            'session_id': "test-session-123",
            'start_time': "2024-01-01T12:00:00",
            'last_page': 5,
            'total_pages': 20,
            'status': "running",
            'file_path': "./output/test.xlsx"
        }
        
        session = CrawlingSession.from_dict(data)
        
        assert session.session_id == "test-session-123"
        assert session.start_time == datetime(2024, 1, 1, 12, 0, 0)
        assert session.last_page == 5
        assert session.total_pages == 20
        assert session.status == "running"
        assert session.file_path == "./output/test.xlsx"
    
    def test_update_progress(self):
        """Test updating crawling progress"""
        start_time = datetime.now()
        session = CrawlingSession(
            session_id="test-session-123",
            start_time=start_time,
            last_page=1,
            total_pages=10,
            status="running",
            file_path="./output/test.xlsx"
        )
        
        # Update progress
        session.update_progress(5, 15)
        
        assert session.last_page == 5
        assert session.total_pages == 15
    
    def test_update_progress_without_total_pages(self):
        """Test updating progress without changing total_pages"""
        start_time = datetime.now()
        session = CrawlingSession(
            session_id="test-session-123",
            start_time=start_time,
            last_page=1,
            total_pages=10,
            status="running",
            file_path="./output/test.xlsx"
        )
        
        # Update only current page
        session.update_progress(7)
        
        assert session.last_page == 7
        assert session.total_pages == 10  # Unchanged
    
    def test_mark_completed(self):
        """Test marking session as completed"""
        start_time = datetime.now()
        session = CrawlingSession(
            session_id="test-session-123",
            start_time=start_time,
            last_page=1,
            total_pages=10,
            status="running",
            file_path="./output/test.xlsx"
        )
        
        session.mark_completed()
        
        assert session.status == "completed"
    
    def test_mark_interrupted(self):
        """Test marking session as interrupted"""
        start_time = datetime.now()
        session = CrawlingSession(
            session_id="test-session-123",
            start_time=start_time,
            last_page=1,
            total_pages=10,
            status="running",
            file_path="./output/test.xlsx"
        )
        
        session.mark_interrupted()
        
        assert session.status == "interrupted" 