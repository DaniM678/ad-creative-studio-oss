import json
import pytest
from ad_creative_studio.catalog import normalize_products
from ad_creative_studio.ads_builder import build_ad_variants
from ad_creative_studio.storyboard import StoryboardGenerator


def test_full_pipeline():
    raw = [
        {
            "id": 1,
            "name": "<b>Smart</b> Espresso Machine",
            "price": "399,99",
            "currency": "eur",
            "category": "Kitchen",
            "highlights": ["15-bar pump", "PID temperature control"],
            "image_url": "https://example.com/espresso.jpg",
        }
    ]
    products = normalize_products(raw)
    assert len(products) == 1
    assert products[0].name == "Smart Espresso Machine"
    assert products[0].price == 399.99

    ads = build_ad_variants(products[0])
    assert len(ads) == 2
    assert {a.channel for a in ads} == {"meta_ads", "google_ads"}

    sb = StoryboardGenerator(aspect_ratio="16:9", target_duration=15).build(products[0], "TestBrand")
    parsed = json.loads(sb.to_json())
    assert len(parsed["scenes"]) == 3
    assert parsed["scenes"][-1]["end_sec"] == 15.0


def test_skips_incomplete_products():
    raw = [
        {"id": 2, "name": "", "image_url": "https://example.com/a.jpg"},
        {"id": 3, "name": "Valid Item", "image_url": ""},
    ]
    assert normalize_products(raw) == []


def test_vertical_storyboard_and_duration_validation():
    product = normalize_products(
        [
            {
                "id": 4,
                "name": "Studio Microphone",
                "price": 149.0,
                "image_url": "https://example.com/mic.jpg",
            }
        ]
    )[0]

    sb = StoryboardGenerator(aspect_ratio="9:16", target_duration=10).build(product)
    assert sb.aspect_ratio == "9:16"
    assert sb.scenes[-1].end_sec == 10.0

    with pytest.raises(ValueError):
        StoryboardGenerator(target_duration=4)
