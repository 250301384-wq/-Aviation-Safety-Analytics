#!/usr/bin/env python3
"""
Data initialization script for Aviation Safety Analytics
Creates the data directory and generates sample data
"""

from utils.io import generate_historical_aviation_data
import streamlit as st

def main():
    print("🚀 Initializing Aviation Safety Data...")
    print("=" * 50)
    
    # Generate and save data
    df = generate_historical_aviation_data()
    
    print(f"✅ Data initialization complete!")
    print(f"📊 Records generated: {len(df)} years (1908-2009)")
    print(f"💾 Files created in data/ directory:")
    print("   ├─ aviation_safety_processed.csv")
    print("   └─ aviation_safety_processed.parquet")
    print(f"📈 Data range: {df['year'].min()} - {df['year'].max()}")
    print(f"📋 Total crashes: {df['crashes'].sum():,}")
    print("=" * 50)
    print("🎯 You can now run: streamlit run app.py")

if __name__ == "__main__":
    main()