import pandas as pd
from db_manager import get_db_engine

def load_data_to_dataframe(query):
    """
    Executes a SQL query and returns the results as a Pandas DataFrame.
    """
    engine = get_db_engine()
    
    if engine:
        try:
            # Pandas reads the SQL directly into a DataFrame
            df = pd.read_sql(query, engine)
            print(f"✅ Data loaded successfully! Rows retrieved: {len(df)}")
            return df
        except Exception as e:
            print(f"❌ Error executing query: {e}")
            return None
    else:
        return None

def get_detailed_sales_report():
    """
    Joins sales and products tables to get a complete report.
    This replaces manual VLOOKUPs or complex Excel work.
    """
    # We write the SQL query here
    sql_query = """
    SELECT 
        s.sale_id,
        s.sale_date,
        p.product_name,
        p.category,
        s.quantity,
        s.total_amount
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    ORDER BY s.sale_date;
    """
    
    # Pass the query to our loading function
    df = load_data_to_dataframe(sql_query)
    return df

# Test the extraction
if __name__ == "__main__":
    print("--- Extracting Sales Data ---")
    df_sales = get_detailed_sales_report()
    
    if df_sales is not None:
        print("\n--- Preview of Data (First 5 Rows) ---")
        print(df_sales.head())