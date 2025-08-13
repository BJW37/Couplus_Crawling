import time
import random
from typing import List, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from fake_useragent import UserAgent
from ...domain.services.web_scraping_service import WebScrapingService
from ...domain.entities.product_category import ProductCategory


class CouplusScrapingService(WebScrapingService):
    """Selenium-based implementation of WebScrapingService for Couplus website"""
    
    def __init__(self, base_url: str = "https://www.couplus.co.kr/category_min"):
        self.base_url = base_url
        self.driver: Optional[webdriver.Chrome] = None
        self.wait: Optional[WebDriverWait] = None
        self.ua = UserAgent()
    
    def setup_session(self) -> bool:
        """Setup web scraping session with anti-detection measures"""
        try:
            # Configure Chrome options for anti-detection
            chrome_options = Options()
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # Set random user agent
            user_agent = self.ua.random
            chrome_options.add_argument(f'--user-agent={user_agent}')
            
            # Initialize Chrome driver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Execute script to remove webdriver property
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            # Set window size to common resolution
            self.driver.set_window_size(1920, 1080)
            
            # Initialize wait object
            self.wait = WebDriverWait(self.driver, 10)
            
            # Navigate to base URL
            self.driver.get(self.base_url)
            
            # Wait for page to load
            time.sleep(random.uniform(2, 4))
            
            return True
            
        except Exception as e:
            print(f"Error setting up web scraping session: {str(e)}")
            return False
    
    def scrape_page(self, page_number: int) -> List[ProductCategory]:
        """Scrape product categories from a specific page"""
        try:
            if not self.driver:
                raise RuntimeError("Web driver not initialized")
            
            # Navigate to specific page if not page 1
            if page_number > 1:
                self._navigate_to_page(page_number)
            
            # Wait for page content to load
            self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".category-item")))
            
            # Add random delay to simulate human behavior
            time.sleep(random.uniform(1, 3))
            
            # Extract category information
            categories = self._extract_categories()
            
            return categories
            
        except Exception as e:
            print(f"Error scraping page {page_number}: {str(e)}")
            return []
    
    def get_total_pages(self) -> Optional[int]:
        """Get total number of pages available for scraping"""
        try:
            if not self.driver:
                return None
            
            # Look for pagination elements
            pagination_elements = self.driver.find_elements(By.CSS_SELECTOR, ".pagination .page-item")
            
            if pagination_elements:
                # Get the last page number
                page_numbers = []
                for element in pagination_elements:
                    try:
                        page_num = int(element.text.strip())
                        page_numbers.append(page_num)
                    except ValueError:
                        continue
                
                return max(page_numbers) if page_numbers else 1
            
            return 1
            
        except Exception as e:
            print(f"Error getting total pages: {str(e)}")
            return None
    
    def is_page_accessible(self, page_number: int) -> bool:
        """Check if a specific page is accessible"""
        try:
            if not self.driver:
                return False
            
            # Try to navigate to the page
            if page_number > 1:
                self._navigate_to_page(page_number)
            
            # Check if page content is loaded
            try:
                self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".category-item")))
                return True
            except:
                return False
                
        except Exception:
            return False
    
    def cleanup_session(self) -> None:
        """Cleanup web scraping session"""
        try:
            if self.driver:
                self.driver.quit()
                self.driver = None
                self.wait = None
        except Exception as e:
            print(f"Error cleaning up session: {str(e)}")
    
    def add_random_delay(self) -> None:
        """Add random delay to avoid detection"""
        delay = random.uniform(2, 5)
        time.sleep(delay)
    
    def _navigate_to_page(self, page_number: int) -> None:
        """Navigate to a specific page number"""
        try:
            # Look for pagination link
            page_link = self.driver.find_element(By.XPATH, f"//a[contains(text(), '{page_number}')]")
            page_link.click()
            
            # Wait for page to load
            time.sleep(random.uniform(2, 4))
            
        except Exception as e:
            print(f"Error navigating to page {page_number}: {str(e)}")
            raise
    
    def _extract_categories(self) -> List[ProductCategory]:
        """Extract category information from current page"""
        categories = []
        
        try:
            # Find all category items on the page
            category_elements = self.driver.find_elements(By.CSS_SELECTOR, ".category-item")
            
            for element in category_elements:
                try:
                    category = self._extract_single_category(element)
                    if category:
                        categories.append(category)
                except Exception as e:
                    print(f"Error extracting single category: {str(e)}")
                    continue
            
        except Exception as e:
            print(f"Error extracting categories: {str(e)}")
        
        return categories
    
    def _extract_single_category(self, element) -> Optional[ProductCategory]:
        """Extract information from a single category element"""
        try:
            # Extract category hierarchy (this will need to be adjusted based on actual HTML structure)
            main_category = element.find_element(By.CSS_SELECTOR, ".main-category").text.strip()
            middle_category = element.find_element(By.CSS_SELECTOR, ".middle-category").text.strip()
            sub_category = element.find_element(By.CSS_SELECTOR, ".sub-category").text.strip()
            detail_category = element.find_element(By.CSS_SELECTOR, ".detail-category").text.strip()
            
            # Extract link
            link_element = element.find_element(By.CSS_SELECTOR, "a")
            link = link_element.get_attribute("href")
            
            # Extract metrics (these selectors need to be adjusted based on actual HTML)
            try:
                avg_price_text = element.find_element(By.CSS_SELECTOR, ".avg-price").text.strip()
                average_sales_price = self._parse_price(avg_price_text)
            except:
                average_sales_price = None
            
            try:
                review_count_text = element.find_element(By.CSS_SELECTOR, ".review-count").text.strip()
                average_review_count = self._parse_number(review_count_text)
            except:
                average_review_count = None
            
            try:
                view_count_text = element.find_element(By.CSS_SELECTOR, ".view-count").text.strip()
                average_view_count = self._parse_number(view_count_text)
            except:
                average_view_count = None
            
            return ProductCategory(
                main_category=main_category,
                middle_category=middle_category,
                sub_category=sub_category,
                detail_category=detail_category,
                link=link,
                average_sales_price=average_sales_price,
                average_review_count=average_review_count,
                average_view_count=average_view_count
            )
            
        except Exception as e:
            print(f"Error extracting single category: {str(e)}")
            return None
    
    def _parse_price(self, price_text: str) -> Optional[float]:
        """Parse price text to float value"""
        try:
            # Remove currency symbols and commas, convert to float
            cleaned = price_text.replace('원', '').replace(',', '').replace('₩', '').strip()
            return float(cleaned)
        except:
            return None
    
    def _parse_number(self, number_text: str) -> Optional[int]:
        """Parse number text to integer value"""
        try:
            # Remove common suffixes and convert to int
            cleaned = number_text.replace('개', '').replace('건', '').replace(',', '').strip()
            return int(cleaned)
        except:
            return None 