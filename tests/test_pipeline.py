import json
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
