#!/usr/bin/env python3
"""
Main entry point for Couplus crawling application
"""

import argparse
import sys
import os
from pathlib import Path

# Import from the package
from ..infrastructure.storage.excel_exporter_impl import ExcelExporterImpl
from ..infrastructure.storage.excel_category_repository import ExcelCategoryRepository
from ..infrastructure.storage.excel_session_repository import ExcelSessionRepository
from ..infrastructure.scraping.couplus_scraping_service import CouplusScrapingService
from ..application.usecases.crawl_categories import CrawlCategoriesUseCase


def main():
    """Main function to run the crawling application"""
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Couplus Category Crawler')
    parser.add_argument('--start-page', type=int, default=1, help='Starting page number (default: 1)')
    parser.add_argument('--max-pages', type=int, help='Maximum number of pages to crawl')
    parser.add_argument('--resume-session', type=str, help='Resume from existing session ID')
    parser.add_argument('--output-dir', type=str, default='./output', help='Output directory for Excel files')
    parser.add_argument('--base-url', type=str, default='https://www.couplus.co.kr/category_min', 
                       help='Base URL for crawling')
    
    args = parser.parse_args()
    
    try:
        # Create output directory if it doesn't exist
        os.makedirs(args.output_dir, exist_ok=True)
        
        # Initialize dependencies
        print("Initializing crawling application...")
        
        # Create Excel exporter
        excel_exporter = ExcelExporterImpl()
        
        # Create repositories
        categories_file = os.path.join(args.output_dir, "couplus_categories.xlsx")
        sessions_file = os.path.join(args.output_dir, "couplus_sessions.xlsx")
        
        category_repository = ExcelCategoryRepository(excel_exporter, categories_file)
        session_repository = ExcelSessionRepository(excel_exporter, sessions_file)
        
        # Create web scraping service
        web_scraping_service = CouplusScrapingService(args.base_url)
        
        # Create use case
        crawl_use_case = CrawlCategoriesUseCase(
            category_repository=category_repository,
            session_repository=session_repository,
            web_scraping_service=web_scraping_service
        )
        
        # Execute crawling
        print(f"Starting crawling process...")
        print(f"Start page: {args.start_page}")
        if args.max_pages:
            print(f"Max pages: {args.max_pages}")
        if args.resume_session:
            print(f"Resuming session: {args.resume_session}")
        
        session = crawl_use_case.execute(
            start_page=args.start_page,
            max_pages=args.max_pages,
            resume_from_session=args.resume_session
        )
        
        print(f"\nCrawling completed successfully!")
        print(f"Session ID: {session.session_id}")
        print(f"Output file: {session.file_path}")
        print(f"Total pages processed: {session.last_page}")
        
        # Show progress
        progress = crawl_use_case.get_crawling_progress(session.session_id)
        if progress:
            print(f"\nFinal Progress:")
            print(f"Status: {progress['status']}")
            print(f"Current page: {progress['current_page']}")
            print(f"Total pages: {progress['total_pages']}")
            print(f"Start time: {progress['start_time']}")
        
    except KeyboardInterrupt:
        print("\nCrawling interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"Error during crawling: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main() 