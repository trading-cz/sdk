"""Broker client registry and factory — powered by SDK ModelRegistry.

Usage::

    from tradingcz.executor.adapters.broker.broker_client_factory import (
        broker_registry,
        create_broker_client,
    )

    @broker_registry.register("alpaca")
    class AlpacaTradingClient(BaseTradingClient):
        ...

    client = await create_broker_client("alpaca")
"""

from tradingcz.sdk.broker.base_broker_client import BaseTradingClient
from tradingcz.sdk.lang.factory_registry import FactoryRegistry

broker_registry: FactoryRegistry[str, type[BaseTradingClient]] = FactoryRegistry()


async def create_broker_client(broker_name: str) -> BaseTradingClient:
    """Create a trading client based on the selected broker."""
    try:
        client_cls, _ = broker_registry.get(broker_name)
    except KeyError:
        raise ValueError(f"Stock broker not registered: {broker_name}") from None
    client: BaseTradingClient = await client_cls.create()  # type: ignore[attr-defined]
    return client
