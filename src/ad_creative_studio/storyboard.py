from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from typing import Literal
from ad_creative_studio.catalog import NormalizedProduct

AspectRatio = Literal["16:9", "9:16", "1:1"]


@dataclass
class SceneSpec:
    scene_number: int
    start_sec: float
    end_sec: float
    visual_direction: str
    motion_style: str
    on_screen_text: str
    voiceover_cue: str


@dataclass
class VideoStoryboard:
    project_title: str
    brand_name: str
    aspect_ratio: AspectRatio
    total_duration_sec: int
    asset_url: str
    scenes: list[SceneSpec] = field(default_factory=list)

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(asdict(self), indent=indent, ensure_ascii=False)


class StoryboardGenerator:
    """Builds deterministic TV, commercial, and animation scene storyboards."""

    def __init__(self, aspect_ratio: AspectRatio = "16:9", target_duration: int = 15) -> None:
        if target_duration < 6:
            raise ValueError("target_duration must be at least 6 seconds.")
        self.aspect_ratio: AspectRatio = aspect_ratio
        self.target_duration = target_duration

    def build(self, product: NormalizedProduct, brand_name: str = "Studio Brand") -> VideoStoryboard:
        hook_end = round(self.target_duration * 0.25, 1)
        body_end = round(self.target_duration * 0.75, 1)
        end_sec = float(self.target_duration)

        highlight_line = (
            ", ".join(product.highlights[:2])
            if product.highlights
            else f"Crafted for {product.category}"
        )

        scenes = [
            SceneSpec(
                scene_number=1,
                start_sec=0.0,
                end_sec=hook_end,
                visual_direction=f"Hero reveal of {product.name} on clean studio backdrop ({self.aspect_ratio}).",
                motion_style="Smooth dolly-in with subtle rim-light sweep",
                on_screen_text=product.name,
                voiceover_cue=f"Meet {product.name}.",
            ),
            SceneSpec(
                scene_number=2,
                start_sec=hook_end,
                end_sec=body_end,
                visual_direction=f"Animated callout overlays highlighting key features from {product.image_url}.",
                motion_style="2.5D parallax product orbit with kinetic typography",
                on_screen_text=highlight_line,
                voiceover_cue=f"Designed with {highlight_line.lower()}.",
            ),
            SceneSpec(
                scene_number=3,
                start_sec=body_end,
                end_sec=end_sec,
                visual_direction=f"End-card lockup with {brand_name} logo, price badge, and clear CTA.",
                motion_style="Clean ease-out frame settle",
                on_screen_text=f"{product.price:.2f} {product.currency} — {product.cta_label}",
                voiceover_cue=f"Available now from {product.price:.2f} {product.currency}. {product.cta_label}.",
            ),
        ]

        return VideoStoryboard(
            project_title=f"{product.name} - Commercial Spot",
            brand_name=brand_name,
            aspect_ratio=self.aspect_ratio,
            total_duration_sec=self.target_duration,
            asset_url=product.image_url,
            scenes=scenes,
        )
