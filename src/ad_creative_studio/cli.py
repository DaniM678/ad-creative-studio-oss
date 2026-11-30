from __future__ import annotations

import argparse
import json
from pathlib import Path
from ad_creative_studio.catalog import normalize_products
from ad_creative_studio.ads_builder import build_ad_variants
from ad_creative_studio.storyboard import StoryboardGenerator


def main() -> None:
    parser = argparse.ArgumentParser(description="Ad Creative Studio OSS CLI")
    parser.add_argument("--input", required=True, help="Path to input catalog JSON file")
    parser.add_argument("--output-dir", default="./dist", help="Directory for generated outputs")
    parser.add_argument("--aspect-ratio", default="16:9", choices=["16:9", "9:16", "1:1"])
    parser.add_argument("--duration", type=int, default=15, help="Target commercial duration in seconds")
    parser.add_argument("--brand", default="Sunlight Studio", help="Brand name for end-cards")
    args = parser.parse_args()

    raw_data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    products = normalize_products(raw_data)

    out_path = Path(args.output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    all_ads = []
    storyboards = []
    sb_gen = StoryboardGenerator(aspect_ratio=args.aspect_ratio, target_duration=args.duration)

    for product in products:
        all_ads.extend([v.to_dict() for v in build_ad_variants(product)])
        sb = sb_gen.build(product, brand_name=args.brand)
        storyboards.append(json.loads(sb.to_json()))

    (out_path / "ad_variants.json").write_text(json.dumps(all_ads, indent=2), encoding="utf-8")
    (out_path / "storyboards.json").write_text(json.dumps(storyboards, indent=2), encoding="utf-8")
    print(f"Processed {len(products)} products -> {out_path.resolve()}")


if __name__ == "__main__":
    main()
