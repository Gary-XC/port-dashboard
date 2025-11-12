import pandas as pd
import yfinance as yf

def get_data(tickers, end, years):
    start = pd.to_datetime(end) - pd.DateOffset(years = years)
    
    raw = yf.download(
        tickers = tickers,
        start = start,
        end = end,
        auto_adjust=False,      
        group_by = 'column',     
        threads = True
    )

    raw.columns.names = ['field', 'ticker'] # type: ignore
    df = raw.stack(level='ticker') # type: ignore
    df.index.names = ['date', 'ticker']

    df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_') 
    
    return df