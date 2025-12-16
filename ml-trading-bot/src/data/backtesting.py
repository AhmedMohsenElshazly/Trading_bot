from datetime import datetime, timedelta
import pandas as pd

def backtest_strategy(strategy, historical_data):
    results = []
    for index, row in historical_data.iterrows():
        date = row['date']
        price = row['price']
        signal = strategy.generate_signal(price)

        if signal == 'buy':
            results.append({'date': date, 'action': 'buy', 'price': price})
        elif signal == 'sell':
            results.append({'date': date, 'action': 'sell', 'price': price})

    return pd.DataFrame(results)

def simulate_trades(trade_data):
    total_profit = 0
    for i in range(1, len(trade_data)):
        if trade_data.iloc[i]['action'] == 'sell':
            profit = trade_data.iloc[i]['price'] - trade_data.iloc[i-1]['price']
            total_profit += profit

    return total_profit

def load_historical_data(file_path):
    data = pd.read_csv(file_path)
    data['date'] = pd.to_datetime(data['date'])
    return data.sort_values('date')

def run_backtest(strategy, file_path):
    historical_data = load_historical_data(file_path)
    trade_data = backtest_strategy(strategy, historical_data)
    total_profit = simulate_trades(trade_data)
    return total_profit, trade_data