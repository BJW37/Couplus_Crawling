from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities.product_category import ProductCategory


class CategoryRepository(ABC):
    """Abstract repository interface for product category data access"""
    
    @abstractmethod
    def save_categories(self, categories: List[ProductCategory]) -> bool:
        """Save multiple product categories"""
        pass
    
    @abstractmethod
    def get_all_categories(self) -> List[ProductCategory]:
        """Retrieve all saved product categories"""
        pass
    
    @abstractmethod
    def get_categories_by_page(self, page: int) -> List[ProductCategory]:
        """Retrieve categories for a specific page"""
        pass
    
    @abstractmethod
    def update_categories(self, categories: List[ProductCategory]) -> bool:
        """Update existing categories"""
        pass
    
    @abstractmethod
    def get_last_page(self) -> Optional[int]:
        """Get the last processed page number"""
        pass
    
    @abstractmethod
    def clear_all(self) -> bool:
        """Clear all stored data"""
        pass 