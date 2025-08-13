# Couplus Crawling Project

A web scraping application for extracting product category and sales data from Couplus website using Clean Architecture principles.

## Features

- Extract category hierarchy (main, middle, sub, detail categories)
- Collect product links, average sales price, review count, and view count
- Anti-detection mechanisms to avoid security blocks
- Excel export with real-time updates
- Resume functionality from last saved page

## Architecture

This project follows Clean Architecture principles with SOLID design patterns:

- **Domain Layer**: Core business entities and interfaces
- **Application Layer**: Use cases and business logic
- **Infrastructure Layer**: External services (web scraping, storage)
- **Presentation Layer**: Main application entry point

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run tests:
```bash
pytest tests/
```

3. Run the application:
```bash
python src/presentation/main.py
```

## Project Structure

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