from __future__ import annotations

import html
import re
from typing import Any
from pydantic import BaseModel, Field, field_validator


class NormalizedProduct(BaseModel):
    """Standardized representation of a WooCommerce / e-commerce catalog item."""

    id: int
    name: str
    price: float
    currency: str = "EUR"
    category: str = "General"
    highlights: list[str] = Field(default_factory=list)
    image_url: str
    cta_label: str = "Shop Now"

    @field_validator("name", "category", "cta_label", mode="before")
    @classmethod
    def clean_text(cls, value: Any) -> str:
        if not value:
            return ""
        text = html.unescape(str(value))
        text = re.sub(r"<[^>]+>", "", text)
        return " ".join(text.split()).strip()

    @field_validator("price", mode="before")
    @classmethod
    def parse_price(cls, value: Any) -> float:
        if isinstance(value, (int, float)):
            return round(float(value), 2)
        cleaned = re.sub(r"[^\d.,]", "", str(value)).replace(",", ".")
        return round(float(cleaned), 2)


def normalize_products(raw_items: list[dict[str, Any]]) -> list[NormalizedProduct]:
    """Validate and normalize raw WooCommerce product payloads."""
    normalized: list[NormalizedProduct] = []
    for item in raw_items:
        if not item.get("name") or not item.get("image_url"):
            continue
        product = NormalizedProduct(
            id=int(item["id"]),
            name=item["name"],
            price=item.get("price", 0.0),
            currency=str(item.get("currency", "EUR")).upper(),
            category=item.get("category", "General"),
            highlights=item.get("highlights", [])[:5],
            image_url=str(item["image_url"]).strip(),
            cta_label=item.get("cta_label", "Learn More"),
        )
        normalized.append(product)
    return normalized
