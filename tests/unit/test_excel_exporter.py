import pytest
import os
import tempfile
from src.infrastructure.storage.excel_exporter_impl import ExcelExporterImpl
from src.domain.entities.product_category import ProductCategory


class TestExcelExporterImpl:
    """Unit tests for ExcelExporterImpl"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.exporter = ExcelExporterImpl()
        self.temp_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.temp_dir, "test_categories.xlsx")
    
    def teardown_method(self):
        """Cleanup test fixtures"""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        if os.path.exists(self.temp_dir):
            os.rmdir(self.temp_dir)
    
    def test_export_categories_new_file(self):
        """Test exporting categories to a new Excel file"""
        categories = [
            ProductCategory(
                main_category="전자제품",
                middle_category="스마트폰",
                sub_category="갤럭시",
                detail_category="갤럭시S24",
                link="https://example.com/galaxy-s24",
                average_sales_price=1200000.0,
                average_review_count=150,
                average_view_count=2500
            ),
            ProductCategory(
                main_category="의류",
                middle_category="상의",
                sub_category="티셔츠",
                detail_category="",
                link="https://example.com/tshirt",
                average_sales_price=None,
                average_review_count=None,
                average_view_count=None
            )
        ]
        
        result = self.exporter.export_categories(categories, self.test_file)
        
        assert result is True
        assert os.path.exists(self.test_file)
        
        # Verify file contents
        exported_categories = self.exporter.read_categories(self.test_file)
        assert len(exported_categories) == 2
        
        # Check first category
        assert exported_categories[0].main_category == "전자제품"
        assert exported_categories[0].middle_category == "스마트폰"
        assert exported_categories[0].average_sales_price == 1200000.0
        
        # Check second category
        assert exported_categories[1].main_category == "의류"
        assert exported_categories[1].average_sales_price is None
    
    def test_export_categories_empty_list(self):
        """Test exporting empty categories list returns False"""
        result = self.exporter.export_categories([], self.test_file)
        
        assert result is False
        assert not os.path.exists(self.test_file)
    
    def test_append_categories_to_existing_file(self):
        """Test appending categories to existing Excel file"""
        # First, create initial categories
        initial_categories = [
            ProductCategory(
                main_category="전자제품",
                middle_category="스마트폰",
                sub_category="갤럭시",
                detail_category="갤럭시S24",
                link="https://example.com/galaxy-s24",
                average_sales_price=1200000.0,
                average_review_count=150,
                average_view_count=2500
            )
        ]
        
        self.exporter.export_categories(initial_categories, self.test_file)
        
        # Then append new categories
        new_categories = [
            ProductCategory(
                main_category="의류",
                middle_category="상의",
                sub_category="티셔츠",
                detail_category="",
                link="https://example.com/tshirt",
                average_sales_price=None,
                average_review_count=None,
                average_view_count=None
            )
        ]
        
        result = self.exporter.append_categories(new_categories, self.test_file)
        
        assert result is True
        
        # Verify all categories are present
        all_categories = self.exporter.read_categories(self.test_file)
        assert len(all_categories) == 2
        assert all_categories[0].main_category == "전자제품"
        assert all_categories[1].main_category == "의류"
    
    def test_read_categories_from_nonexistent_file(self):
        """Test reading categories from non-existent file returns empty list"""
        categories = self.exporter.read_categories("nonexistent_file.xlsx")
        
        assert categories == []
    
    def test_file_exists(self):
        """Test file_exists method"""
        # File doesn't exist initially
        assert self.exporter.file_exists(self.test_file) is False
        
        # Create file
        categories = [
            ProductCategory(
                main_category="전자제품",
                middle_category="스마트폰",
                sub_category="갤럭시",
                detail_category="갤럭시S24",
                link="https://example.com/galaxy-s24",
                average_sales_price=1200000.0,
                average_review_count=150,
                average_view_count=2500
            )
        ]
        
        self.exporter.export_categories(categories, self.test_file)
        
        # File should exist now
        assert self.exporter.file_exists(self.test_file) is True
    
    def test_get_last_page_from_file(self):
        """Test getting last page from Excel file"""
        # File doesn't exist initially
        last_page = self.exporter.get_last_page_from_file(self.test_file)
        assert last_page == 0
        
        # Create file with categories
        categories = [
            ProductCategory(
                main_category="전자제품",
                middle_category="스마트폰",
                sub_category="갤럭시",
                detail_category="갤럭시S24",
                link="https://example.com/galaxy-s24",
                average_sales_price=1200000.0,
                average_review_count=150,
                average_view_count=2500
            )
        ]
        
        self.exporter.export_categories(categories, self.test_file)
        
        # Should estimate pages based on category count
        last_page = self.exporter.get_last_page_from_file(self.test_file)
        assert last_page >= 1
    
    def test_update_last_page(self):
        """Test updating last page in Excel file"""
        # Create initial file
        categories = [
            ProductCategory(
                main_category="전자제품",
                middle_category="스마트폰",
                sub_category="갤럭시",
                detail_category="갤럭시S24",
                link="https://example.com/galaxy-s24",
                average_sales_price=1200000.0,
                average_review_count=150,
                average_view_count=2500
            )
        ]
        
        self.exporter.export_categories(categories, self.test_file)
        
        # Update last page
        result = self.exporter.update_last_page(self.test_file, 5)
        
        assert result is True
        
        # Verify last page was updated
        last_page = self.exporter.get_last_page_from_file(self.test_file)
        assert last_page == 5
    
    def test_update_last_page_nonexistent_file(self):
        """Test updating last page in non-existent file returns False"""
        result = self.exporter.update_last_page("nonexistent_file.xlsx", 5)
        
        assert result is False 