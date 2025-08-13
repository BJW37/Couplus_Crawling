import pandas as pd
import os
from typing import List, Optional
from ...domain.repositories.category_repository import CategoryRepository
from ...domain.entities.product_category import ProductCategory
from ...application.interfaces.excel_exporter import ExcelExporter


class ExcelCategoryRepository(CategoryRepository):
    """Excel-based implementation of CategoryRepository"""
    
    def __init__(self, excel_exporter: ExcelExporter, file_path: str):
        self.excel_exporter = excel_exporter
        self.file_path = file_path
        self._categories_cache: List[ProductCategory] = []
        self._load_existing_categories()
    
    def save_categories(self, categories: List[ProductCategory]) -> bool:
        """Save categories to Excel file"""
        try:
            if self.excel_exporter.file_exists(self.file_path):
                # Append to existing file
                success = self.excel_exporter.append_categories(categories, self.file_path)
            else:
                # Create new file
                success = self.excel_exporter.export_categories(categories, self.file_path)
            
            if success:
                # Update cache
                self._categories_cache.extend(categories)
                return True
            return False
            
        except Exception as e:
            print(f"Error saving categories to Excel: {str(e)}")
            return False
    
    def get_all_categories(self) -> List[ProductCategory]:
        """Get all categories from cache"""
        return self._categories_cache.copy()
    
    def get_categories_by_page(self, page: int) -> List[ProductCategory]:
        """Get categories for a specific page (not implemented for Excel storage)"""
        # For Excel storage, we don't track pages separately
        # This method returns all categories
        return self.get_all_categories()
    
    def update_categories(self, categories: List[ProductCategory]) -> bool:
        """Update existing categories in Excel file"""
        try:
            # Replace all categories
            success = self.excel_exporter.export_categories(categories, self.file_path)
            if success:
                self._categories_cache = categories.copy()
                return True
            return False
            
        except Exception as e:
            print(f"Error updating categories in Excel: {str(e)}")
            return False
    
    def get_last_page(self) -> Optional[int]:
        """Get last processed page from Excel file"""
        try:
            return self.excel_exporter.get_last_page_from_file(self.file_path)
        except Exception:
            return None
    
    def clear_all(self) -> bool:
        """Clear all stored data"""
        try:
            if os.path.exists(self.file_path):
                os.remove(self.file_path)
            self._categories_cache.clear()
            return True
        except Exception as e:
            print(f"Error clearing data: {str(e)}")
            return False
    
    def _load_existing_categories(self):
        """Load existing categories from Excel file into cache"""
        try:
            if self.excel_exporter.file_exists(self.file_path):
                self._categories_cache = self.excel_exporter.read_categories(self.file_path)
            else:
                self._categories_cache = []
        except Exception as e:
            print(f"Error loading existing categories: {str(e)}")
            self._categories_cache = [] 