# ml-trading-bot Documentation

## Overview
The ML Trading Bot is a Python-based trading bot that utilizes sentiment analysis to inform trading decisions. It leverages the FinBERT model for sentiment analysis of news headlines and interacts with the Alpaca trading API for executing trades.

## Project Structure
```
ml-trading-bot
├── src
│   ├── finbert_utils.py          # Functions for sentiment analysis using FinBERT
│   ├── tradingbot.py             # Implementation of the MLTrader class for trading strategy
│   ├── __init__.py               # Marks the src directory as a Python package
│   ├── strategies
│   │   └── ml_trader.py          # Contains the MLTrader class for trading strategy
│   ├── brokers
│   │   └── alpaca_client.py       # Interacts with the Alpaca trading API
│   ├── data
│   │   └── backtesting.py         # Functions for backtesting trading strategies
│   └── utils
│       └── helpers.py            # Utility functions for various tasks
├── tests
│   ├── test_finbert_utils.py     # Unit tests for finbert_utils.py
│   └── test_tradingbot.py        # Unit tests for tradingbot.py
├── notebooks
│   └── analysis.ipynb            # Jupyter notebook for data analysis and visualization
├── requirements.txt               # Lists required Python packages
├── pyproject.toml                # Project configuration and dependencies
├── .env.example                   # Example of environment variables needed
├── .gitignore                     # Specifies files to ignore in version control
└── README.md                      # Documentation for the project
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd ml-trading-bot
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Set up your Alpaca API keys in the `.env` file based on the `.env.example` template.
2. Run the trading bot:
   ```
   python src/tradingbot.py
   ```

## Testing
To run the tests, use:
```
pytest tests/
```

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.