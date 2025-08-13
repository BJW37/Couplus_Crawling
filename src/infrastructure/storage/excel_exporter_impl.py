import pandas as pd
import os
from typing import List
from ...application.interfaces.excel_exporter import ExcelExporter
from ...domain.entities.product_category import ProductCategory


class ExcelExporterImpl(ExcelExporter):
    """Pandas-based implementation of ExcelExporter"""
    
    def export_categories(self, categories: List[ProductCategory], file_path: str) -> bool:
        """Export product categories to Excel file"""
        try:
            if not categories:
                return False
            
            # Convert categories to DataFrame
            categories_data = [cat.to_dict() for cat in categories]
            df = pd.DataFrame(categories_data)
            
            # Create Excel file with categories sheet
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Categories', index=False)
                
                # Add metadata sheet
                metadata = {
                    'total_categories': len(categories),
                    'export_timestamp': pd.Timestamp.now().isoformat(),
                    'last_page': 1
                }
                metadata_df = pd.DataFrame([metadata])
                metadata_df.to_excel(writer, sheet_name='Metadata', index=False)
            
            return True
            
        except Exception as e:
            print(f"Error exporting categories to Excel: {str(e)}")
            return False
    
    def append_categories(self, categories: List[ProductCategory], file_path: str) -> bool:
        """Append new categories to existing Excel file"""
        try:
            if not categories:
                return False
            
            # Read existing categories
            existing_categories = self.read_categories(file_path)
            
            # Combine existing and new categories
            all_categories = existing_categories + categories
            
            # Export all categories
            return self.export_categories(all_categories, file_path)
            
        except Exception as e:
            print(f"Error appending categories to Excel: {str(e)}")
            return False
    
    def read_categories(self, file_path: str) -> List[ProductCategory]:
        """Read product categories from Excel file"""
        try:
            if not os.path.exists(file_path):
                return []
            
            # Read categories sheet
            df = pd.read_excel(file_path, sheet_name='Categories')
            
            categories = []
            for _, row in df.iterrows():
                category_dict = row.to_dict()
                
                # Convert NaN values back to None for optional fields
                for key, value in category_dict.items():
                    if pd.isna(value):
                        category_dict[key] = None
                
                category = ProductCategory.from_dict(category_dict)
                categories.append(category)
            
            return categories
            
        except Exception as e:
            print(f"Error reading categories from Excel: {str(e)}")
            return []
    
    def file_exists(self, file_path: str) -> bool:
        """Check if Excel file exists"""
        return os.path.exists(file_path)
    
    def get_last_page_from_file(self, file_path: str) -> int:
        """Get the last processed page number from Excel file"""
        try:
            if not os.path.exists(file_path):
                return 0
            
            # Try to read metadata sheet
            try:
                metadata_df = pd.read_excel(file_path, sheet_name='Metadata')
                if not metadata_df.empty:
                    last_page = metadata_df.iloc[0].get('last_page', 0)
                    return int(last_page) if last_page else 0
            except Exception:
                pass
            
            # If metadata not available, estimate from categories count
            # Assuming 20 categories per page (typical for e-commerce sites)
            categories = self.read_categories(file_path)
            estimated_pages = max(1, len(categories) // 20)
            return estimated_pages
            
        except Exception as e:
            print(f"Error getting last page from Excel: {str(e)}")
            return 0
    
    def update_last_page(self, file_path: str, page_number: int) -> bool:
        """Update the last processed page number in Excel file"""
        try:
            if not os.path.exists(file_path):
                return False
            
            # Read existing data
            categories = self.read_categories(file_path)
            
            # Create metadata
            metadata = {
                'total_categories': len(categories),
                'export_timestamp': pd.Timestamp.now().isoformat(),
                'last_page': page_number
            }
            
            # Rewrite file with updated metadata
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                if categories:
                    categories_data = [cat.to_dict() for cat in categories]
                    df = pd.DataFrame(categories_data)
                    df.to_excel(writer, sheet_name='Categories', index=False)
                
                metadata_df = pd.DataFrame([metadata])
                metadata_df.to_excel(writer, sheet_name='Metadata', index=False)
            
            return True
            
        except Exception as e:
            print(f"Error updating last page in Excel: {str(e)}")
            return False 