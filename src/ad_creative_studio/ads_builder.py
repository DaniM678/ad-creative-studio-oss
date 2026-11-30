from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any
from ad_creative_studio.catalog import NormalizedProduct


@dataclass
class AdVariant:
    product_id: int
    channel: str
    headline: str
    primary_text: str
    description: str
    image_url: str
    price_tag: str
    cta: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def build_ad_variants(product: NormalizedProduct) -> list[AdVariant]:
    """Generate structured ad variants for Meta Ads and Google Ads."""
    price_tag = f"{product.price:.2f} {product.currency}"
    bullet_summary = " • ".join(product.highlights[:3]) if product.highlights else product.category

    meta_variant = AdVariant(
        product_id=product.id,
        channel="meta_ads",
        headline=product.name[:40],
        primary_text=f"{product.name} — {bullet_summary}. Starting at {price_tag}.",
        description=f"Explore {product.category} collection",
        image_url=product.image_url,
        price_tag=price_tag,
        cta=product.cta_label,
    )

    google_variant = AdVariant(
        product_id=product.id,
        channel="google_ads",
        headline=f"{product.name[:25]} | {price_tag}"[:30],
        primary_text=f"{product.name}. {bullet_summary}."[:90],
        description=f"Official {product.category} catalog. Order online."[:90],
        image_url=product.image_url,
        price_tag=price_tag,
        cta=product.cta_label,
    )

    return [meta_variant, google_variant]
