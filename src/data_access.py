"""
Data access layer with role-based filtering
"""
import json
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional


class DataAccess:
    def __init__(self, students_path: str = "data/students.json", admins_path: str = "data/admins.json"):
        """Initialize data access with student and admin data"""
        with open(students_path, 'r') as f:
            self.students_data = json.load(f)
        
        with open(admins_path, 'r') as f:
            self.admins_data = json.load(f)
        
        self.students_df = pd.DataFrame(self.students_data)
        self.admins_df = pd.DataFrame(self.admins_data)
    
    def get_admin_context(self, admin_id: str) -> Optional[Dict]:
        """Get admin details and access scope"""
        admin = self.admins_df[self.admins_df['admin_id'] == admin_id]
        if admin.empty:
            return None
        return admin.iloc[0].to_dict()
    
    def apply_role_filter(self, df: pd.DataFrame, admin_context: Dict) -> pd.DataFrame:
        """Apply role-based access control filters"""
        filtered_df = df.copy()
        
        # Filter by region (all admins are region-scoped)
        if admin_context['region'] is not None:
            filtered_df = filtered_df[filtered_df['region'] == admin_context['region']]
        
        # Filter by grade if admin is grade-specific
        if admin_context['grade'] is not None and not pd.isna(admin_context['grade']):
            filtered_df = filtered_df[filtered_df['grade'] == admin_context['grade']]
        
        # Filter by class if admin is class-specific
        if admin_context['class'] is not None and not pd.isna(admin_context['class']):
            filtered_df = filtered_df[filtered_df['class'] == admin_context['class']]
        
        return filtered_df
    
    def get_accessible_data(self, admin_id: str) -> pd.DataFrame:
        """Get all data accessible to the admin"""
        admin_context = self.get_admin_context(admin_id)
        if not admin_context:
            return pd.DataFrame()
        
        return self.apply_role_filter(self.students_df, admin_context)
