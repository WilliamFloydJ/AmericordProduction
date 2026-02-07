"""
Mock Database for Testing
Provides sample data in a realistic format
"""

from datetime import datetime, timedelta
from typing import List, Dict, Any


class MockDatabase:
    """Mock database with sample production data"""

    @staticmethod
    def get_sample_data() -> List[Dict[str, Any]]:
        """
        Get sample production data
        
        Returns:
            List of dictionaries with production records
        """
        today = datetime.now()
        return [
            {
                "ID": 1001,
                "Date": (today - timedelta(days=3)).strftime("%Y-%m-%d"),
                "Product": "Widget A",
                "Quantity": 150,
                "Status": "Completed",
                "Operator": "John Smith"
            },
            {
                "ID": 1002,
                "Date": (today - timedelta(days=3)).strftime("%Y-%m-%d"),
                "Product": "Widget B",
                "Quantity": 200,
                "Status": "Completed",
                "Operator": "Jane Doe"
            },
            {
                "ID": 1003,
                "Date": (today - timedelta(days=2)).strftime("%Y-%m-%d"),
                "Product": "Widget A",
                "Quantity": 175,
                "Status": "In Progress",
                "Operator": "John Smith"
            },
            {
                "ID": 1004,
                "Date": (today - timedelta(days=2)).strftime("%Y-%m-%d"),
                "Product": "Component X",
                "Quantity": 300,
                "Status": "Completed",
                "Operator": "Mike Johnson"
            },
            {
                "ID": 1005,
                "Date": (today - timedelta(days=1)).strftime("%Y-%m-%d"),
                "Product": "Widget C",
                "Quantity": 125,
                "Status": "Completed",
                "Operator": "Sarah Wilson"
            },
            {
                "ID": 1006,
                "Date": today.strftime("%Y-%m-%d"),
                "Product": "Widget B",
                "Quantity": 180,
                "Status": "In Progress",
                "Operator": "Jane Doe"
            },
            {
                "ID": 1007,
                "Date": today.strftime("%Y-%m-%d"),
                "Product": "Component X",
                "Quantity": 220,
                "Status": "Pending",
                "Operator": "Tom Brown"
            },
            {
                "ID": 1008,
                "Date": (today + timedelta(days=1)).strftime("%Y-%m-%d"),
                "Product": "Widget A",
                "Quantity": 160,
                "Status": "Scheduled",
                "Operator": "John Smith"
            },
            {
                "ID": 1009,
                "Date": (today + timedelta(days=2)).strftime("%Y-%m-%d"),
                "Product": "Component Y",
                "Quantity": 280,
                "Status": "Scheduled",
                "Operator": "Lisa Chen"
            },
            {
                "ID": 1010,
                "Date": (today + timedelta(days=3)).strftime("%Y-%m-%d"),
                "Product": "Widget C",
                "Quantity": 190,
                "Status": "Scheduled",
                "Operator": "David Lee"
            },
        ]

    @staticmethod
    def get_this_week_data() -> List[Dict[str, Any]]:
        """
        Get data for this week only
        
        Returns:
            List of dictionaries with this week's records
        """
        today = datetime.now()
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)
        
        all_data = MockDatabase.get_sample_data()
        week_data = []
        
        for record in all_data:
            record_date = datetime.strptime(record["Date"], "%Y-%m-%d")
            if week_start <= record_date <= week_end:
                week_data.append(record)
        
        return week_data
