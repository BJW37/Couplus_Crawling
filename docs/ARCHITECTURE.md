# Couplus Crawling Project Architecture

## Overview

This project implements a web scraping application for the Couplus website using Clean Architecture principles and SOLID design patterns. The application extracts product category information and saves it to Excel files with resume functionality.

## Architecture Layers

### 1. Domain Layer (`src/domain/`)

The innermost layer containing business entities and core business logic.

#### Entities
- **ProductCategory**: Represents a product category with hierarchical structure
  - Main, middle, sub, and detail categories
  - Product link, average sales price, review count, and view count
- **CrawlingSession**: Tracks crawling progress and session state
  - Session ID, start time, current page, total pages
  - Status (running, completed, interrupted)

#### Repositories (Interfaces)
- **CategoryRepository**: Abstract interface for category data access
- **SessionRepository**: Abstract interface for session management

#### Services (Interfaces)
- **WebScrapingService**: Abstract interface for web scraping operations

### 2. Application Layer (`src/application/`)

Contains use cases and business logic orchestration.

#### Use Cases
- **CrawlCategoriesUseCase**: Main business logic for crawling process
  - Creates new sessions or resumes existing ones
  - Coordinates between repositories and services
  - Handles progress tracking and error recovery

#### Interfaces
- **ExcelExporter**: Abstract interface for Excel operations

### 3. Infrastructure Layer (`src/infrastructure/`)

Implements external concerns and adapters.

#### Storage
- **ExcelExporterImpl**: Pandas-based Excel export/import implementation
- **ExcelCategoryRepository**: Excel-based category data storage
- **ExcelSessionRepository**: Excel-based session management

#### Scraping
- **CouplusScrapingService**: Selenium-based web scraping implementation
  - Anti-detection measures (random delays, user agents)
  - Page navigation and data extraction

### 4. Presentation Layer (`src/presentation/`)

Entry point and user interface.

#### Main Script
- **main.py**: Command-line interface with argument parsing
  - Start page configuration
  - Session resumption
  - Output directory management

## Design Patterns

### SOLID Principles

1. **Single Responsibility**: Each class has one reason to change
2. **Open/Closed**: Open for extension, closed for modification
3. **Liskov Substitution**: Implementations can be swapped
4. **Interface Segregation**: Clients depend only on needed interfaces
5. **Dependency Inversion**: High-level modules don't depend on low-level modules

### Clean Architecture Benefits

- **Testability**: Business logic can be tested without external dependencies
- **Maintainability**: Clear separation of concerns
- **Flexibility**: Easy to swap implementations (e.g., different storage backends)
- **Independence**: Business rules don't depend on external frameworks

## Data Flow

```
User Input → Main Script → Use Case → Services/Repositories → External Systems
    ↑                                                              ↓
    ←─────────────── Progress Updates ←─────────────────────────────
```

## Anti-Detection Features

- Random delays between requests
- Rotating user agents
- Selenium stealth mode
- Human-like browsing patterns

## Resume Functionality

- Session state persistence in Excel
- Automatic recovery from interruptions
- Progress tracking across sessions
- Configurable start points 