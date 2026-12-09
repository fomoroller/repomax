#!/usr/bin/env python3
"""
Placeholder Python code for file3.py
"""

import os
import json
import csv

def save_to_json(data, filename="output.json"):
    """
    Save data to a JSON file
    """
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
    return f"Data saved to {filename}"

def read_from_json(filename="output.json"):
    """
    Read data from a JSON file
    """
    if not os.path.exists(filename):
        return None
    
    with open(filename, 'r') as f:
        return json.load(f)

def save_to_csv(data, headers, filename="output.csv"):
    """
    Save data to a CSV file
    """
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data)
    return f"Data saved to {filename}"

def list_files_in_directory(directory="."):
    """
    List all files in a directory
    """
    return [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]

if __name__ == "__main__":
    print("File handling utilities in file3.py")
    
    # Example usage
    sample_data = {
        "name": "Example Data",
        "values": [1, 2, 3, 4, 5],
        "metadata": {
            "created": "2023-01-01",
            "version": "1.0"
        }
    }
    
    print(f"Files in current directory: {list_files_in_directory()}")
    print("This is a placeholder script in file3.py")
