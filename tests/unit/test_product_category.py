import pytest
from src.domain.entities.product_category import ProductCategory


class TestProductCategory:
    """Unit tests for ProductCategory entity"""
    
    def test_create_valid_product_category(self):
        """Test creating a valid ProductCategory instance"""
        category = ProductCategory(
            main_category="전자제품",
            middle_category="스마트폰",
            sub_category="갤럭시",
            detail_category="갤럭시S24",
            link="https://example.com/galaxy-s24",
            average_sales_price=1200000.0,
            average_review_count=150,
            average_view_count=2500
        )
        
        assert category.main_category == "전자제품"
        assert category.middle_category == "스마트폰"
        assert category.sub_category == "갤럭시"
        assert category.detail_category == "갤럭시S24"
        assert category.link == "https://example.com/galaxy-s24"
        assert category.average_sales_price == 1200000.0
        assert category.average_review_count == 150
        assert category.average_view_count == 2500
    
    def test_create_product_category_with_optional_fields_none(self):
        """Test creating ProductCategory with optional fields as None"""
        category = ProductCategory(
            main_category="의류",
            middle_category="상의",
            sub_category="티셔츠",
            detail_category="",
            link="https://example.com/tshirt",
            average_sales_price=None,
            average_review_count=None,
            average_view_count=None
        )
        
        assert category.main_category == "의류"
        assert category.middle_category == "상의"
        assert category.sub_category == "티셔츠"
        assert category.detail_category == ""
        assert category.link == "https://example.com/tshirt"
        assert category.average_sales_price is None
        assert category.average_review_count is None
        assert category.average_view_count is None
    
    def test_create_product_category_missing_main_category(self):
        """Test creating ProductCategory without main_category raises ValueError"""
        with pytest.raises(ValueError, match="Main and middle categories are required"):
            ProductCategory(
                main_category="",
                middle_category="스마트폰",
                sub_category="갤럭시",
                detail_category="갤럭시S24",
                link="https://example.com/galaxy-s24",
                average_sales_price=1200000.0,
                average_review_count=150,
                average_view_count=2500
            )
    
    def test_create_product_category_missing_middle_category(self):
        """Test creating ProductCategory without middle_category raises ValueError"""
        with pytest.raises(ValueError, match="Main and middle categories are required"):
            ProductCategory(
                main_category="전자제품",
                middle_category="",
                sub_category="갤럭시",
                detail_category="갤럭시S24",
                link="https://example.com/galaxy-s24",
                average_sales_price=1200000.0,
                average_review_count=150,
                average_view_count=2500
            )
    
    def test_to_dict(self):
        """Test converting ProductCategory to dictionary"""
        category = ProductCategory(
            main_category="전자제품",
            middle_category="스마트폰",
            sub_category="갤럭시",
            detail_category="갤럭시S24",
            link="https://example.com/galaxy-s24",
            average_sales_price=1200000.0,
            average_review_count=150,
            average_view_count=2500
        )
        
        result = category.to_dict()
        
        expected = {
            'main_category': "전자제품",
            'middle_category': "스마트폰",
            'sub_category': "갤럭시",
            'detail_category': "갤럭시S24",
            'link': "https://example.com/galaxy-s24",
            'average_sales_price': 1200000.0,
            'average_review_count': 150,
            'average_view_count': 2500
        }
        
        assert result == expected
    
    def test_from_dict(self):
        """Test creating ProductCategory from dictionary"""
        data = {
            'main_category': "전자제품",
            'middle_category': "스마트폰",
            'sub_category': "갤럭시",
            'detail_category': "갤럭시S24",
            'link': "https://example.com/galaxy-s24",
            'average_sales_price': 1200000.0,
            'average_review_count': 150,
            'average_view_count': 2500
        }
        
        category = ProductCategory.from_dict(data)
        
        assert category.main_category == "전자제품"
        assert category.middle_category == "스마트폰"
        assert category.sub_category == "갤럭시"
        assert category.detail_category == "갤럭시S24"
        assert category.link == "https://example.com/galaxy-s24"
        assert category.average_sales_price == 1200000.0
        assert category.average_review_count == 150
        assert category.average_view_count == 2500
    
    def test_from_dict_with_missing_optional_fields(self):
        """Test creating ProductCategory from dictionary with missing optional fields"""
        data = {
            'main_category': "의류",
            'middle_category': "상의",
            'sub_category': "티셔츠",
            'detail_category': "",
            'link': "https://example.com/tshirt"
            # Missing optional fields
        }
        
        category = ProductCategory.from_dict(data)
        
        assert category.main_category == "의류"
        assert category.middle_category == "상의"
        assert category.sub_category == "티셔츠"
        assert category.detail_category == ""
        assert category.link == "https://example.com/tshirt"
        assert category.average_sales_price is None
        assert category.average_review_count is None
        assert category.average_view_count is None 