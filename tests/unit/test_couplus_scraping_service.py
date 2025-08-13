import pytest
from unittest.mock import Mock, MagicMock, patch
from src.infrastructure.scraping.couplus_scraping_service import CouplusScrapingService
from src.domain.entities.product_category import ProductCategory


class TestCouplusScrapingService:
    """Unit tests for CouplusScrapingService"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.service = CouplusScrapingService("https://www.couplus.co.kr/category_min")
    
    def test_parse_price_valid_input(self):
        """Test parsing valid price text"""
        # Test Korean won format
        assert self.service._parse_price("616,624") == 616624
        assert self.service._parse_price("24,061원") == 24061
        assert self.service._parse_price("₩50,154") == 50154
        
        # Test without currency symbols
        assert self.service._parse_price("12345") == 12345
        
        # Test None input
        assert self.service._parse_price("") is None
    
    def test_parse_price_invalid_input(self):
        """Test parsing invalid price text"""
        assert self.service._parse_price("N/A") is None
        assert self.service._parse_price("가격정보없음") is None
        assert self.service._parse_price("---") is None
    
    def test_parse_number_valid_input(self):
        """Test parsing valid number text"""
        # Test with Korean suffixes
        assert self.service._parse_number("3,464개") == 3464
        assert self.service._parse_number("731건") == 731
        assert self.service._parse_number("209,910") == 209910
        
        # Test without suffixes
        assert self.service._parse_number("12345") == 12345
        
        # Test None input
        assert self.service._parse_number("") is None
    
    def test_parse_number_invalid_input(self):
        """Test parsing invalid number text"""
        assert self.service._parse_number("N/A") is None
        assert self.service._parse_number("정보없음") is None
        assert self.service._parse_number("---") is None
    
    @patch('selenium.webdriver.Chrome')
    @patch('selenium.webdriver.chrome.service.Service')
    @patch('webdriver_manager.chrome.ChromeDriverManager')
    def test_setup_session_success(self, mock_driver_manager, mock_service, mock_driver):
        """Test successful session setup"""
        # Mock dependencies
        mock_driver_manager.return_value.install.return_value = "/path/to/chromedriver"
        mock_driver.return_value = Mock()
        
        # Mock driver methods
        mock_driver_instance = Mock()
        mock_driver.return_value = mock_driver_instance
        mock_driver_instance.execute_script.return_value = None
        mock_driver_instance.set_window_size.return_value = None
        mock_driver_instance.get.return_value = None
        
        # Mock UserAgent
        with patch('fake_useragent.UserAgent') as mock_ua:
            mock_ua_instance = Mock()
            mock_ua_instance.random = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            mock_ua.return_value = mock_ua_instance
            
            # Mock WebDriverWait
            with patch('selenium.webdriver.support.ui.WebDriverWait') as mock_wait:
                mock_wait_instance = Mock()
                mock_wait.return_value = mock_wait_instance
                
                result = self.service.setup_session()
                
                assert result is True
                assert self.service.driver is not None
                assert self.service.wait is not None
    
    @patch('selenium.webdriver.Chrome')
    def test_setup_session_failure(self, mock_driver):
        """Test session setup failure"""
        # Mock driver to raise exception
        mock_driver.side_effect = Exception("Chrome driver error")
        
        result = self.service.setup_session()
        
        assert result is False
        assert self.service.driver is None
    
    def test_cleanup_session(self):
        """Test session cleanup"""
        # Mock driver
        mock_driver = Mock()
        self.service.driver = mock_driver
        
        self.service.cleanup_session()
        
        mock_driver.quit.assert_called_once()
        assert self.service.driver is None
        assert self.service.wait is None
    
    def test_add_random_delay(self):
        """Test random delay addition"""
        import time
        
        start_time = time.time()
        self.service.add_random_delay()
        end_time = time.time()
        
        # Should have added some delay (at least 0.1 seconds)
        assert end_time - start_time >= 0.1
    
    @patch('time.sleep')
    def test_add_random_delay_mocked(self, mock_sleep):
        """Test random delay with mocked time.sleep"""
        self.service.add_random_delay()
        
        # Should call sleep once
        mock_sleep.assert_called_once()
        
        # Should call with a float value
        call_args = mock_sleep.call_args[0][0]
        assert isinstance(call_args, float)
        assert 2 <= call_args <= 5


class TestCouplusScrapingServiceIntegration:
    """Integration tests for CouplusScrapingService with HTML parsing"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.service = CouplusScrapingService("https://www.couplus.co.kr/category_min")
    
    def test_extract_single_category_from_html(self):
        """Test extracting category from HTML table row"""
        # Mock HTML table row element
        mock_row = Mock()
        
        # Mock table cells with actual data from the HTML
        mock_cells = []
        
        # 대카테고리, 중카테고리, 소카테고리, 세부카테고리
        for text in ["가전디지털", "TV/영상가전", "TV", "39인치 이하"]:
            mock_cell = Mock()
            mock_cell.text = text
            mock_cells.append(mock_cell)
        
        # 링크 (4번째 컬럼)
        mock_link_cell = Mock()
        mock_link_element = Mock()
        mock_link_element.get_attribute.return_value = "https://www.coupang.com/np/categories/178458"
        mock_link_cell.find_element.return_value = mock_link_element
        mock_cells.append(mock_link_cell)
        
        # 평균판매가, 평균리뷰수, 평균조회수
        for text in ["616,624", "3,464", "209,910"]:
            mock_cell = Mock()
            mock_cell.text = text
            mock_cells.append(mock_cell)
        
        mock_row.find_elements.return_value = mock_cells
        
        # Extract category
        category = self.service._extract_single_category(mock_row)
        
        # Verify extraction
        assert category is not None
        assert category.main_category == "가전디지털"
        assert category.middle_category == "TV/영상가전"
        assert category.sub_category == "TV"
        assert category.detail_category == "39인치 이하"
        assert category.link == "https://www.coupang.com/np/categories/178458"
        assert category.average_sales_price == 616624
        assert category.average_review_count == 3464
        assert category.average_view_count == 209910
    
    def test_extract_single_category_invalid_row(self):
        """Test extracting category from invalid table row"""
        # Mock row with insufficient cells
        mock_row = Mock()
        mock_row.find_elements.return_value = [Mock()] * 5  # Only 5 cells, need 8
        
        category = self.service._extract_single_category(mock_row)
        
        assert category is None
    
    def test_parse_price_with_commas(self):
        """Test parsing price with comma separators"""
        assert self.service._parse_price("1,234,567") == 1234567
        assert self.service._parse_price("50,000원") == 50000
        assert self.service._parse_price("₩25,000") == 25000
    
    def test_parse_number_with_commas(self):
        """Test parsing numbers with comma separators"""
        assert self.service._parse_number("1,234,567개") == 1234567
        assert self.service._parse_number("50,000건") == 50000
        assert self.service._parse_number("25,000") == 25000 