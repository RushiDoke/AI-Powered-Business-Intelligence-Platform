import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.linear_model import LinearRegression

def process_dataset(filepath):
    
    df = pd.read_csv(filepath)
    df.drop_duplicates(inplace=True)
    df.fillna(df.mean(numeric_only=True), inplace=True)
    
    
    iso_forest = IsolationForest(contamination=0.05)
    df['anomaly'] = iso_forest.fit_predict(df[['Sales', 'Profit']])
    
    return df

def forecast_revenue(df, future_periods=30):
    
    daily_sales = df.groupby('Order Date')['Sales'].sum().reset_index()
    X = pd.to_numeric(pd.to_datetime(daily_sales['Order Date'])).values.reshape(-1, 1)
    y = daily_sales['Sales'].values
    
    model = LinearRegression()
    model.fit(X, y)
    return model 