from alpaca_trade_api import REST

class AlpacaClient:
    def __init__(self, api_key: str, api_secret: str, base_url: str = "https://paper-api.alpaca.markets"):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.api = REST(api_key, api_secret, base_url=base_url)

    def get_account(self):
        return self.api.get_account()

    def get_positions(self):
        return self.api.list_positions()

    def create_order(self, symbol: str, qty: int, side: str, order_type: str = "market", take_profit: float = None, stop_loss: float = None):
        order_params = {
            "symbol": symbol,
            "qty": qty,
            "side": side,
            "type": order_type,
            "time_in_force": "gtc"
        }
        if take_profit is not None:
            order_params["take_profit"] = {"limit_price": take_profit}
        if stop_loss is not None:
            order_params["stop_loss"] = {"limit_price": stop_loss}
        
        return self.api.submit_order(**order_params)

    def get_news(self, symbol: str, start: str, end: str):
        return self.api.get_news(symbol=symbol, start=start, end=end)