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
                "Production Order": "PO-2401",
                "DueDate": (today - timedelta(days=3)).strftime("%Y-%m-%d"),
                "Item #": "AC-1001",
                "Description": "Power Cord 6ft 14/3 SJT",
                "Quantity": 150,
                "End 1": "5-15P",
                "End 2": "C13",
                "Status": "Completed"
            },
            {
                "Production Order": "PO-2402",
                "DueDate": (today - timedelta(days=3)).strftime("%Y-%m-%d"),
                "Item #": "AC-1002",
                "Description": "Extension Cord 25ft 16/3 SJTW",
                "Quantity": 200,
                "End 1": "5-15P",
                "End 2": "5-15R",
                "Status": "Completed"
            },
            {
                "Production Order": "PO-2403",
                "DueDate": (today - timedelta(days=2)).strftime("%Y-%m-%d"),
                "Item #": "AC-1003",
                "Description": "Heavy Duty Cord 12/3 SJTOW",
                "Quantity": 175,
                "End 1": "5-20P",
                "End 2": "TT",
                "Status": "In Progress"
            },
            {
                "Production Order": "PO-2404",
                "DueDate": (today - timedelta(days=2)).strftime("%Y-%m-%d"),
                "Item #": "AC-1004",
                "Description": "Computer Power Cord 10ft 18/3",
                "Quantity": 300,
                "End 1": "C14",
                "End 2": "C13",
                "Status": "Completed"
            },
            {
                "Production Order": "PO-2405",
                "DueDate": (today - timedelta(days=1)).strftime("%Y-%m-%d"),
                "Item #": "AC-1005",
                "Description": "Twist Lock Cord 12/3 SJTOW",
                "Quantity": 125,
                "End 1": "L6-20P",
                "End 2": "L6-20R",
                "Status": "Completed"
            },
            {
                "Production Order": "PO-2406",
                "DueDate": today.strftime("%Y-%m-%d"),
                "Item #": "AC-1006",
                "Description": "Extension Cord 50ft 12/3 SJTW",
                "Quantity": 180,
                "End 1": "5-15P",
                "End 2": "5-15R",
                "Status": "In Progress"
            },
            {
                "Production Order": "PO-2407",
                "DueDate": today.strftime("%Y-%m-%d"),
                "Item #": "AC-1007",
                "Description": "Server Power Cord 18/3 SJT",
                "Quantity": 220,
                "End 1": "C14",
                "End 2": "C19",
                "Status": "Pending"
            },
            {
                "Production Order": "PO-2408",
                "DueDate": (today + timedelta(days=1)).strftime("%Y-%m-%d"),
                "Item #": "AC-1008",
                "Description": "Hospital Grade Cord 14/3 SJT",
                "Quantity": 160,
                "End 1": "5-15PH",
                "End 2": "C13",
                "Status": "Scheduled"
            },
            {
                "Production Order": "PO-2409",
                "DueDate": (today + timedelta(days=2)).strftime("%Y-%m-%d"),
                "Item #": "AC-1009",
                "Description": "Locking Cord 16/3 SJTO",
                "Quantity": 280,
                "End 1": "5-15PCL",
                "End 2": "5-15R",
                "Status": "Scheduled"
            },
            {
                "Production Order": "PO-2410",
                "DueDate": (today + timedelta(days=3)).strftime("%Y-%m-%d"),
                "Item #": "AC-1010",
                "Description": "Industrial Cord 10/3 SJTOW",
                "Quantity": 190,
                "End 1": "L14-30P",
                "End 2": "L14-30R",
                "Status": "Scheduled"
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
            record_date = datetime.strptime(record["DueDate"], "%Y-%m-%d")
            if week_start <= record_date <= week_end:
                week_data.append(record)
        
        return week_data
