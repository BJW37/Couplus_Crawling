import pandas as pd
import os
from typing import Optional, List
from ...domain.repositories.session_repository import SessionRepository
from ...domain.entities.crawling_session import CrawlingSession
from ...application.interfaces.excel_exporter import ExcelExporter


class ExcelSessionRepository(SessionRepository):
    """Excel-based implementation of SessionRepository"""
    
    def __init__(self, excel_exporter: ExcelExporter, file_path: str):
        self.excel_exporter = excel_exporter
        self.file_path = file_path
        self._sessions_cache: List[CrawlingSession] = []
        self._load_existing_sessions()
    
    def save_session(self, session: CrawlingSession) -> bool:
        """Save crawling session to Excel file"""
        try:
            # Add to cache
            self._sessions_cache.append(session)
            
            # Save to Excel
            sessions_data = [s.to_dict() for s in self._sessions_cache]
            df = pd.DataFrame(sessions_data)
            
            # Create or update Excel file
            if os.path.exists(self.file_path):
                with pd.ExcelWriter(self.file_path, mode='a', if_sheet_exists='replace') as writer:
                    df.to_excel(writer, sheet_name='Sessions', index=False)
            else:
                df.to_excel(self.file_path, sheet_name='Sessions', index=False)
            
            return True
            
        except Exception as e:
            print(f"Error saving session to Excel: {str(e)}")
            return False
    
    def get_session(self, session_id: str) -> Optional[CrawlingSession]:
        """Get crawling session by ID"""
        for session in self._sessions_cache:
            if session.session_id == session_id:
                return session
        return None
    
    def get_latest_session(self) -> Optional[CrawlingSession]:
        """Get the most recent crawling session"""
        if not self._sessions_cache:
            return None
        
        # Sort by start time and return the latest
        sorted_sessions = sorted(self._sessions_cache, key=lambda x: x.start_time, reverse=True)
        return sorted_sessions[0]
    
    def update_session(self, session: CrawlingSession) -> bool:
        """Update existing session"""
        try:
            # Find and update session in cache
            for i, existing_session in enumerate(self._sessions_cache):
                if existing_session.session_id == session.session_id:
                    self._sessions_cache[i] = session
                    break
            
            # Save updated sessions to Excel
            sessions_data = [s.to_dict() for s in self._sessions_cache]
            df = pd.DataFrame(sessions_data)
            
            with pd.ExcelWriter(self.file_path, mode='a', if_sheet_exists='replace') as writer:
                df.to_excel(writer, sheet_name='Sessions', index=False)
            
            return True
            
        except Exception as e:
            print(f"Error updating session in Excel: {str(e)}")
            return False
    
    def delete_session(self, session_id: str) -> bool:
        """Delete crawling session"""
        try:
            # Remove from cache
            self._sessions_cache = [s for s in self._sessions_cache if s.session_id != session_id]
            
            # Save updated sessions to Excel
            sessions_data = [s.to_dict() for s in self._sessions_cache]
            df = pd.DataFrame(sessions_data)
            
            with pd.ExcelWriter(self.file_path, mode='a', if_sheet_exists='replace') as writer:
                df.to_excel(writer, sheet_name='Sessions', index=False)
            
            return True
            
        except Exception as e:
            print(f"Error deleting session from Excel: {str(e)}")
            return False
    
    def get_interrupted_sessions(self) -> List[CrawlingSession]:
        """Get all interrupted sessions"""
        return [s for s in self._sessions_cache if s.status == 'interrupted']
    
    def _load_existing_sessions(self):
        """Load existing sessions from Excel file into cache"""
        try:
            if os.path.exists(self.file_path):
                # Try to read sessions sheet
                try:
                    df = pd.read_excel(self.file_path, sheet_name='Sessions')
                    for _, row in df.iterrows():
                        session_dict = row.to_dict()
                        session = CrawlingSession.from_dict(session_dict)
                        self._sessions_cache.append(session)
                except Exception:
                    # Sessions sheet doesn't exist, start with empty cache
                    self._sessions_cache = []
            else:
                self._sessions_cache = []
                
        except Exception as e:
            print(f"Error loading existing sessions: {str(e)}")
            self._sessions_cache = [] 