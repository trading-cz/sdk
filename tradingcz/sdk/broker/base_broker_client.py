"""Base class for trading clients."""

from abc import ABC, abstractmethod


class BaseTradingClient(ABC):
    """Base class for trading clients."""

    @abstractmethod
    async def deinitialize(self) -> None:
        """Deinitialize the trading client, close streams and clean up resources."""
