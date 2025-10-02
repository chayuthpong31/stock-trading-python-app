import requests
import os
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
LIMIT = 1000

def run_stock_job():
    url = f'https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'
    response = requests.get(url)

    tickers = []

    data = response.json()
    for ticker in data['results']:
        tickers.append(ticker)

    while True:
        print('requesting next page', data['next_url'])
        response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
        data = response.json()
        if 'next_url' not in data:
            break
        for ticker in data['results']:
            tickers.append(ticker)

    import csv

    # Example ticker schema
    example_ticker = {'ticker': 'A', 
                    'name': 'Agilent Technologies Inc.', 
                    'market': 'stocks', 
                    'locale': 'us', 
                    'primary_exchange': 'XNYS', 
                    'type': 'CS', 
                    'active': True, 
                    'currency_name': 'usd', 
                    'cik': '0001090872', 
                    'composite_figi': 'BBG000C2V3D6', 
                    'share_class_figi': 'BBG001SCTQY4', 
                    'last_updated_utc': '2025-09-15T06:04:58.614752783Z'}

    # Write tickers to CSV with the same schema as example_ticker
    csv_filename = 'tickers.csv'
    fieldnames = list(example_ticker.keys())

    with open(csv_filename, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for ticker in tickers:
            # Only write fields that match the schema
            row = {key: ticker.get(key, '') for key in fieldnames}
            writer.writerow(row)

if __name__ == "__main__":
    run_stock_job()