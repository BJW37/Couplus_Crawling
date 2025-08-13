# Actual Couplus Site Structure Analysis

## 🔍 Site Overview

The Couplus website (https://www.couplus.co.kr/category_min) displays category market analysis and new rocket product registration status for the past 10 weeks.

## 📊 HTML Structure Analysis

### Main Table Structure
```html
<table class="data-table table mb-0 tbl-server-info dataTable no-footer" id="DataTables_Table_0">
  <thead>
    <tr>
      <th>대카테고리</th>      <!-- Main Category -->
      <th>중카테고리</th>      <!-- Middle Category -->
      <th>소카테고리</th>      <!-- Sub Category -->
      <th>세부카테고리</th>    <!-- Detail Category -->
      <th>링크</th>            <!-- Link -->
      <th>평균판매가</th>      <!-- Average Sales Price -->
      <th>평균리뷰수</th>      <!-- Average Review Count -->
      <th>평균조회수</th>      <!-- Average View Count -->
      <th>06-09</th>          <!-- Week 1 -->
      <th>06-01</th>          <!-- Week 2 -->
      <!-- ... 10 weeks of data ... -->
      <th>항목체크</th>        <!-- Item Check -->
      <th>비고</th>            <!-- Notes -->
    </tr>
  </thead>
  <tbody>
    <!-- Data rows -->
  </tbody>
</table>
```

### Data Row Example
```html
<tr class="odd">
  <td class="sorting_1">가전디지털</td>                    <!-- Main: Electronics -->
  <td>TV/영상가전</td>                                     <!-- Middle: TV/Video -->
  <td>TV</td>                                              <!-- Sub: TV -->
  <td>39인치 이하</td>                                     <!-- Detail: 39" and below -->
  <td class="text-center">
    <a href="https://www.coupang.com/np/categories/178458">🔗</a>
  </td>
  <td>616,624</td>                                         <!-- Avg Price: ₩616,624 -->
  <td>3,464</td>                                           <!-- Avg Reviews: 3,464 -->
  <td>209,910</td>                                         <!-- Avg Views: 209,910 -->
  <td>0</td>                                               <!-- Week 1: 0 new products -->
  <td>7</td>                                               <!-- Week 2: 7 new products -->
  <!-- ... more weeks ... -->
</tr>
```

## 🎯 Data Extraction Strategy

### 1. Table Row Selection
- **Selector**: `#DataTables_Table_0 tbody tr`
- **Target**: All data rows in the table body
- **Expected**: 10 rows per page (configurable via dropdown)

### 2. Cell Data Extraction
- **Columns 0-3**: Category hierarchy
- **Column 4**: Product link (쿠팡 카테고리 URL)
- **Columns 5-7**: Market metrics
- **Columns 8-17**: Weekly new product counts
- **Columns 18-19**: User interaction fields

### 3. Data Parsing
```python
# Price parsing (with Korean won support)
"616,624" → 616624
"24,061원" → 24061
"₩50,154" → 50154

# Number parsing (with Korean suffixes)
"3,464개" → 3464
"731건" → 731
"209,910" → 209910
```

## 📈 Pagination Structure

### DataTables Implementation
- **Total Entries**: 4,870 categories
- **Entries Per Page**: 10 (default)
- **Total Pages**: 487 pages
- **Navigation**: Previous/Next + Page numbers

### Page Navigation
```html
<div class="dataTables_paginate paging_simple_numbers">
  <a class="paginate_button previous">Previous</a>
  <span>
    <a class="paginate_button current">1</a>
    <a class="paginate_button">2</a>
    <a class="paginate_button">3</a>
    <!-- ... -->
    <a class="paginate_button">487</a>
  </span>
  <a class="paginate_button next">Next</a>
</div>
```

### Page Info Display
```html
<div class="dataTables_info">
  Showing 1 to 10 of 4,870 entries
</div>
```

## 🛠️ Crawler Implementation Updates

### 1. Updated Selectors
```python
# Old selectors (generic)
".category-item"
".main-category"
".avg-price"

# New selectors (actual site)
"#DataTables_Table_0 tbody tr"  # Table rows
"td"                            # Table cells
".paginate_button"              # Page navigation
"#DataTables_Table_0_info"     # Page info
```

### 2. Enhanced Data Extraction
```python
def _extract_single_category(self, element):
    cells = element.find_elements(By.CSS_SELECTOR, "td")
    
    # Category hierarchy (columns 0-3)
    main_category = cells[0].text.strip()
    middle_category = cells[1].text.strip()
    sub_category = cells[2].text.strip()
    detail_category = cells[3].text.strip()
    
    # Link (column 4)
    link = cells[4].find_element(By.CSS_SELECTOR, "a").get_attribute("href")
    
    # Metrics (columns 5-7)
    average_sales_price = self._parse_price(cells[5].text.strip())
    average_review_count = self._parse_number(cells[6].text.strip())
    average_view_count = self._parse_number(cells[7].text.strip())
    
    return ProductCategory(...)
```

### 3. Improved Page Navigation
```python
def _navigate_to_page(self, page_number):
    # Find DataTables pagination button
    page_link = self.driver.find_element(
        By.XPATH, 
        f"//a[@class='paginate_button' and text()='{page_number}']"
    )
    page_link.click()
    
    # Wait for table refresh
    self.wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "#DataTables_Table_0 tbody tr")
    ))
```

## 📊 Expected Data Output

### Sample Extracted Data
```json
{
  "main_category": "가전디지털",
  "middle_category": "TV/영상가전",
  "sub_category": "TV",
  "detail_category": "39인치 이하",
  "link": "https://www.coupang.com/np/categories/178458",
  "average_sales_price": 616624,
  "average_review_count": 3464,
  "average_view_count": 209910
}
```

### Excel File Structure
- **Sheet**: Categories
- **Columns**: 8 main fields
- **Rows**: Up to 4,870 categories
- **Format**: Clean, structured data

## 🚀 Performance Considerations

### Anti-Detection Measures
- **Random Delays**: 2-5 seconds between requests
- **User Agent Rotation**: Different browser identifiers
- **Stealth Mode**: Selenium automation hiding
- **Human-like Behavior**: Realistic browsing patterns

### Processing Speed
- **Pages Per Hour**: ~12-20 pages (with delays)
- **Total Time**: ~24-40 hours for complete crawl
- **Memory Usage**: Minimal (streaming processing)
- **Storage**: Incremental Excel updates

## 🔧 Configuration Options

### Command Line Parameters
```bash
# Basic crawl (all pages)
python3 -m src

# Limited pages
python3 -m src --max-pages 50

# Start from specific page
python3 -m src --start-page 100

# Custom output directory
python3 -m src --output-dir ./couplus_data
```

### Resume Functionality
```bash
# Resume from session
python3 -m src --resume-session <session-id>

# Resume from page
python3 -m src --start-page 200
```

## 📋 Data Quality Notes

### Known Limitations
- **Empty Categories**: Some rows may have empty sub/detail categories
- **Missing Data**: Some metrics may show "N/A" or empty values
- **Dynamic Content**: Page content may change between visits
- **Rate Limiting**: Site may implement anti-bot measures

### Data Validation
- **Required Fields**: Main and middle categories must be present
- **Optional Fields**: Sub/detail categories, metrics may be null
- **Link Validation**: All links should point to valid 쿠팡 URLs
- **Number Formatting**: Korean number formats are automatically parsed

## 🎉 Success Criteria

### Crawling Completion
- ✅ All 487 pages processed
- ✅ 4,870+ categories extracted
- ✅ Clean Excel output generated
- ✅ Session tracking maintained
- ✅ Resume functionality working

### Data Quality
- ✅ Category hierarchy preserved
- ✅ Links properly extracted
- ✅ Numbers correctly parsed
- ✅ Korean text handled
- ✅ Excel formatting clean 