from __future__ import annotations

from typing import Any, Dict, List, Optional
from dataclasses import dataclass


@dataclass
class MintEstimate:
    estimated_stars: int = 0
    user_stars: int = 0
    stars_has_enough: bool = False

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MintEstimate":
        return cls(
            estimated_stars=data.get("estimated_stars", 0),
            user_stars=data.get("user_stars", 0),
            stars_has_enough=data.get("stars_has_enough", False),
        )


@dataclass
class NftMintResult:
    tx_hash: str = ""
    nft_id: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "NftMintResult":
        return cls(
            tx_hash=data.get("tx_hash", ""),
            nft_id=data.get("nft_id", ""),
        )
    
