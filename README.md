# Wealth & Asset Portfolio Manager

A local, secure financial dashboard built with Python and Streamlit for tracking complex assets including real estate, private equity, and energy investments.

## Features

- **Rental Property Manager**: Track properties, cash flow, and renovation costs
- **Green ROI Calculator**: Monitor solar panel and battery system performance
- **Private Equity & Fund Tracker**: Manage committed capital, distributions, and IRR
- **Liability & Refinance Manager**: Track loans and evaluate refinancing opportunities

## Tech Stack

- **Frontend**: Streamlit
- **Backend**: Python
- **Database**: SQLite (local file storage)
- **Visualization**: Plotly

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize the database:
   ```bash
   python init_db.py
   ```
4. Run the application:
   ```bash
   streamlit run app.py
   ```

## Privacy & Security

All data is stored locally in an SQLite database. No data is transmitted to external servers.
