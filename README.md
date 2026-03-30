# Stock Data Dashboard

## Features
- Fetch stock data using API
- View 30-day data
- Get 52-week summary

## Setup
pip install -r requirements.txt  
uvicorn main:app --reload  

## API Endpoints
- /companies
- /data/{symbol}
- /summary/{symbol}