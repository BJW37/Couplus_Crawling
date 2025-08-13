# Couplus Crawling Project Usage Guide

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Couplus_Crawling
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Ensure Chrome browser is installed (required for Selenium)

## Basic Usage

### Start New Crawling Session

```bash
# Start from page 1 with default settings
python3 -m src

# Start from specific page
python3 -m src --start-page 5

# Limit to specific number of pages
python3 -m src --max-pages 10

# Custom output directory
python3 -m src --output-dir ./my_output
```

### Resume Interrupted Session

```bash
# Resume from specific session ID
python3 -m src --resume-session <session-id>

# Resume from specific page
python3 -m src --start-page 15
```

### Custom Configuration

```bash
# Use custom base URL
python3 -m src --base-url "https://custom-site.com/category_min"

# Combine multiple options
python3 -m src --start-page 10 --max-pages 20 --output-dir ./custom_output
```

## Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--start-page` | Starting page number | 1 |
| `--max-pages` | Maximum pages to crawl | Auto-detect |
| `--resume-session` | Resume from session ID | None |
| `--output-dir` | Output directory for files | `./output` |
| `--base-url` | Base URL for crawling | `https://www.couplus.co.kr/category_min` |

## Output Files

The application generates two Excel files:

1. **Categories File** (`couplus_categories.xlsx`)
   - Sheet: `Categories` - Product category data
   - Sheet: `Metadata` - Crawling statistics and last page info

2. **Sessions File** (`couplus_sessions.xlsx`)
   - Sheet: `Sessions` - Crawling session history

### Categories Data Structure

| Column | Description | Example |
|--------|-------------|---------|
| `main_category` | Main product category | 전자제품 |
| `middle_category` | Middle category | 스마트폰 |
| `sub_category` | Sub category | 갤럭시 |
| `detail_category` | Detail category | 갤럭시S24 |
| `link` | Product category URL | https://... |
| `average_sales_price` | Average sales price | 1200000.0 |
| `average_review_count` | Average review count | 150 |
| `average_view_count` | Average view count | 2500 |

## Anti-Detection Features

The application includes several measures to avoid being blocked:

- **Random Delays**: 2-5 second delays between requests
- **User Agent Rotation**: Different browser identifiers for each session
- **Stealth Mode**: Selenium configurations to hide automation
- **Human-like Behavior**: Realistic browsing patterns

## Error Handling

### Common Issues

1. **Web Driver Issues**
   - Ensure Chrome browser is installed
   - Check internet connection
   - Verify target website accessibility

2. **Permission Issues**
   - Ensure write permissions for output directory
   - Check file system access

3. **Network Issues**
   - Verify target website is accessible
   - Check firewall/proxy settings

### Recovery

- **Automatic Resume**: Use `--resume-session` to continue from interruption
- **Page-based Resume**: Use `--start-page` to skip completed pages
- **Session Tracking**: Check session files for progress information

## Performance Considerations

- **Page Processing**: ~3-5 seconds per page (including delays)
- **Memory Usage**: Minimal memory footprint with streaming Excel operations
- **Storage**: Excel files grow incrementally with each page
- **Network**: Respectful crawling with anti-detection delays

## Testing

Run the test suite:

```bash
# All tests
python3 -m pytest tests/

# Unit tests only
python3 -m pytest tests/unit/

# Specific test file
python3 -m pytest tests/unit/test_product_category.py

# With verbose output
python3 -m pytest tests/ -v
```

## Development

### Project Structure

```
src/
├── domain/          # Business entities and interfaces
├── application/     # Use cases and business logic
├── infrastructure/  # External services implementation
└── presentation/    # Main application entry point

tests/
├── unit/           # Unit tests
└── integration/    # Integration tests
```

### Adding New Features

1. **Domain Layer**: Define entities and interfaces
2. **Application Layer**: Implement business logic
3. **Infrastructure Layer**: Create concrete implementations
4. **Tests**: Write comprehensive test coverage
5. **Documentation**: Update relevant documentation

## Troubleshooting

### Debug Mode

Enable detailed logging by modifying the main script:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Common Error Messages

- **"Web driver not initialized"**: Check Chrome installation and permissions
- **"Failed to setup web scraping session"**: Verify internet connection and target site
- **"Error scraping page"**: Check HTML structure or site accessibility
- **"Permission denied"**: Verify file system access rights

### Support

For issues and questions:
1. Check the test suite for expected behavior
2. Review the architecture documentation
3. Examine the error logs and stack traces
4. Verify all dependencies are correctly installed 