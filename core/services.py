import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.linear_model import LinearRegression
import warnings
warnings.filterwarnings('ignore')

def process_and_analyze(filepath):
    """Handles FR-1, FR-2, FR-3, FR-5, and FR-6"""
    
    if filepath.endswith('.csv'):
        try:
            df = pd.read_csv(filepath, encoding='utf-8-sig')
        except UnicodeDecodeError:
            df = pd.read_csv(filepath, encoding='windows-1252')
    else:
        df = pd.read_excel(filepath)
        
    df.drop_duplicates(inplace=True)
    df.columns = [c.strip() for c in df.columns]
    
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())


    kpis = {
       'total_sales': float(df['Sales'].sum()) if 'Sales' in df else 0,
        'total_profit': float(df['Profit'].sum()) if 'Profit' in df else 0,
        'avg_discount': float(df['Discount'].mean() * 100) if 'Discount' in df else 0,
    }

    anomalies_list = []
    if 'Sales' in df and 'Profit' in df:
        iso_forest = IsolationForest(contamination=0.02, random_state=42)
        df['Anomaly'] = iso_forest.fit_predict(df[['Sales', 'Profit']])
        anomalies_data = df[df['Anomaly'] == -1].nlargest(5, 'Sales')
        anomalies_list = anomalies_data[['Sales', 'Profit']].to_dict('records')

    forecast_30_days = 0
    if 'Order Date' in df.columns and 'Sales' in df.columns:
        df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
        daily_sales = df.groupby('Order Date')['Sales'].sum().reset_index()
        daily_sales = daily_sales.dropna()
        
        if len(daily_sales) > 10:
            daily_sales['DayIndex'] = (daily_sales['Order Date'] - daily_sales['Order Date'].min()).dt.days
            X = daily_sales[['DayIndex']]
            y = daily_sales['Sales']
            
            model = LinearRegression()
            model.fit(X, y)
            
            # Predict next 30 days
            last_day = daily_sales['DayIndex'].max()
            future_X = np.array([[last_day + i] for i in range(1, 31)])
            forecast_30_days = float(model.predict(future_X).sum())

    kpis['forecast'] = forecast_30_days
    
    chart_data = {}
    if 'Category' in df.columns:
        cat_data = df.groupby('Category')['Sales'].sum().reset_index()
        chart_data['labels'] = cat_data['Category'].tolist()
        chart_data['values'] = cat_data['Sales'].tolist()

    return kpis, chart_data, anomalies_list