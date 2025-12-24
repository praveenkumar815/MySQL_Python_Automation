import pandas as pd
from data_extractor import get_detailed_sales_report

def transform_data(df):
    """
    Applies basic transformations and validation checks.
    """
    print("--- Starting Transformation ---")
    
    # 1. Validation: Check if data is empty
    if df.empty:
        print("⚠️ Warning: No data found.")
        return df

    # 2. Transformation: Add a 'Tax' column (assuming 10% tax)
    # This demonstrates "feature engineering"
    df['tax_amount'] = df['total_amount'] * 0.10
    
    # 3. Transformation: Calculate 'Net Revenue'
    df['net_revenue'] = df['total_amount'] - df['tax_amount']
    
    # 4. formatting: Round values to 2 decimal places
    df = df.round(2)
    
    print("✅ Transformation complete. Added Tax and Net Revenue columns.")
    return df

def save_to_csv(df, filename="processed_sales_data.csv"):
    """
    Saves the processed data to a CSV file for Power BI or Excel.
    """
    try:
        df.to_csv(filename, index=False)
        print(f"✅ File saved successfully: {filename}")
        print("   (You can now open this file in Power BI or Excel)")
    except Exception as e:
        print(f"❌ Error saving file: {e}")

if __name__ == "__main__":
    print("🚀 Starting Data Pipeline...\n")
    
    # Step 1: Extract
    raw_data = get_detailed_sales_report()
    
    if raw_data is not None:
        # Step 2: Transform
        clean_data = transform_data(raw_data)
        
        # Step 3: Load (Export)
        save_to_csv(clean_data)
        
        print("\n--- Final Data Preview ---")
        print(clean_data.head())
        print("\n🚀 Pipeline finished successfully!")