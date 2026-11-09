"""Alpaca trading client wrapper."""

import logging

from alpaca.trading.client import TradingClient
from alpaca.trading.requests import (
    LimitOrderRequest,
    MarketOrderRequest,
    StopLimitOrderRequest,
    StopOrderRequest,
    TrailingStopOrderRequest,
)

from tradingcz.sdk.broker.alpaca.alpaca_client_settings import AlpacaClientSettings
from tradingcz.sdk.broker.base_broker_client import BaseTradingClient
from tradingcz.sdk.broker.broker_client_factory import broker_registry

logger = logging.getLogger(__name__)
type AlpacaOrderRequest = LimitOrderRequest | MarketOrderRequest | StopLimitOrderRequest | StopOrderRequest | TrailingStopOrderRequest


@broker_registry.register("alpaca")
class AlpacaTradingClient(BaseTradingClient):
    """
    Wrapper class for Alpaca's TradingClient
    """

    def __init__(self) -> None:
        self.settings: AlpacaClientSettings = AlpacaClientSettings()

        self.trading_client: TradingClient = TradingClient(
            api_key=self.settings.api_key.get_secret_value(), secret_key=self.settings.secret_key.get_secret_value(), paper=True
        )

    @classmethod
    def create(cls) -> AlpacaTradingClient:
        """Factory method to create a trading client instance."""
        client = cls()
        return client
