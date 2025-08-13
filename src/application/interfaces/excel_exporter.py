from abc import ABC, abstractmethod
from typing import List
from ...domain.entities.product_category import ProductCategory


class ExcelExporter(ABC):
    """Abstract interface for Excel export operations"""
    
    @abstractmethod
    def export_categories(self, categories: List[ProductCategory], file_path: str) -> bool:
        """Export product categories to Excel file"""
        pass
    
    @abstractmethod
    def append_categories(self, categories: List[ProductCategory], file_path: str) -> bool:
        """Append new categories to existing Excel file"""
        pass
    
    @abstractmethod
    def read_categories(self, file_path: str) -> List[ProductCategory]:
        """Read product categories from Excel file"""
        pass
    
    @abstractmethod
    def file_exists(self, file_path: str) -> bool:
        """Check if Excel file exists"""
        pass
    
    @abstractmethod
    def get_last_page_from_file(self, file_path: str) -> int:
        """Get the last processed page number from Excel file"""
        pass 