from dataclasses import dataclass
from typing import Optional


@dataclass
class ProductCategory:
    """Product category entity representing the hierarchical structure"""
    
    main_category: str
    middle_category: str
    sub_category: str
    detail_category: str
    link: str
    average_sales_price: Optional[float]
    average_review_count: Optional[int]
    average_view_count: Optional[int]
    
    def __post_init__(self):
        """Validate required fields"""
        if not self.main_category or not self.middle_category:
            raise ValueError("Main and middle categories are required")
    
    def to_dict(self) -> dict:
        """Convert entity to dictionary for storage"""
        return {
            'main_category': self.main_category,
            'middle_category': self.middle_category,
            'sub_category': self.sub_category,
            'detail_category': self.detail_category,
            'link': self.link,
            'average_sales_price': self.average_sales_price,
            'average_review_count': self.average_review_count,
            'average_view_count': self.average_view_count
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'ProductCategory':
        """Create entity from dictionary"""
        return cls(
            main_category=data.get('main_category', ''),
            middle_category=data.get('middle_category', ''),
            sub_category=data.get('sub_category', ''),
            detail_category=data.get('detail_category', ''),
            link=data.get('link', ''),
            average_sales_price=data.get('average_sales_price'),
            average_review_count=data.get('average_review_count'),
            average_view_count=data.get('average_view_count')
        ) 