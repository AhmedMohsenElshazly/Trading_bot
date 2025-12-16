def calculate_moving_average(data, window_size):
    if len(data) < window_size:
        return []
    return [sum(data[i:i + window_size]) / window_size for i in range(len(data) - window_size + 1)]

def log_message(message, log_file='trading_bot.log'):
    with open(log_file, 'a') as f:
        f.write(f"{datetime.now()}: {message}\n")

def preprocess_data(data):
    # Implement any necessary data preprocessing steps here
    return data