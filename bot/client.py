import hashlib
import hmac
import os
import time
from urllib.parse import urlencode

import requests
from dotenv import load_dotenv

from .logging_config import setup_logger

load_dotenv()
logger = setup_logger()


class BinanceFuturesClient:
    """Small REST wrapper for Binance USDT-M Futures Testnet."""

    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.base_url = os.getenv(
            "BINANCE_BASE_URL", "https://testnet.binancefuture.com"
        ).rstrip("/")

        if not self.api_key or not self.api_secret:
            raise ValueError(
                "Missing API keys. Add BINANCE_API_KEY and BINANCE_API_SECRET in .env"
            )

    def _sign(self, params: dict) -> str:
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()

    def _headers(self) -> dict:
        return {"X-MBX-APIKEY": self.api_key}

    def post_signed(self, endpoint: str, params: dict) -> dict:
        params = dict(params)
        params["timestamp"] = int(time.time() * 1000)
        params["recvWindow"] = 5000
        params["signature"] = self._sign(params)

        url = f"{self.base_url}{endpoint}"
        safe_params = {k: v for k, v in params.items() if k != "signature"}
        logger.info("API REQUEST | POST %s | params=%s", endpoint, safe_params)

        try:
            response = requests.post(
                url, headers=self._headers(), params=params, timeout=15
            )
            logger.info("API RESPONSE | status=%s | body=%s", response.status_code, response.text)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as exc:
            logger.exception("API ERROR | HTTP error: %s | body=%s", exc, response.text)
            raise RuntimeError(f"Binance API error: {response.text}") from exc
        except requests.exceptions.RequestException as exc:
            logger.exception("NETWORK ERROR | %s", exc)
            raise RuntimeError(f"Network error: {exc}") from exc
