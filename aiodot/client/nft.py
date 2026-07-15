from typing import Dict, List, Any
from ..objects import MintEstimate, NftMintResult


class NftMixin:
    async def mint_estimate(self, operation: str, wallet_address: str) -> MintEstimate:
        data = await self._post("/nft/mint/estimate/", json={
            "operation": operation,
            "wallet_address": wallet_address
        })
        return MintEstimate.from_dict(data)

    async def star_mint(
        self,
        title: str,
        description: str,
        cover_image: str,
        dot_id: str,
        attributes: List[Dict] = None
    ) -> NftMintResult:
        body = {
            "title": title,
            "description": description,
            "cover_image": cover_image,
            "dot_id": dot_id,
        }
        if attributes:
            body["attributes"] = attributes
        data = await self._post("/nft/mint/", json=body)
        return NftMintResult.from_dict(data)