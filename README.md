# Ad Creative Studio OSS

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

**Ad Creative Studio OSS** is a lightweight, open-source Python toolkit and CLI designed for digital agencies, e-commerce developers, and creative technologists. It bridges **WooCommerce catalog synchronization**, **multi-platform ad feed automation**, and **structured video/animation storyboard generation** into a single deterministic pipeline.

## Why This Project Exists

Small businesses and independent creative studios often rely on fragmented workflows when turning product catalogs or service offers into performance ads and animated video spots:
- Commercial feed managers are bloated, expensive, and lock data behind proprietary dashboards.
- Video and animation production pipelines lack standardized JSON schemas to translate campaign briefs into scene-by-scene scripts, aspect ratios, and generative rendering prompts.

This repository provides a clean, self-hosted, MIT-licensed core with zero vendor lock-in.

## Key Features

- **WooCommerce Catalog Normalizer:** Cleans, validates, and standardizes product attributes, pricing, and image assets from WooCommerce REST API exports.
- **Multi-Channel Ad Feed Builder:** Generates ready-to-import structured feeds and ad copy variants formatted for Meta Ads and Google Ads specifications.
- **Video & Animation Storyboard Engine:** Converts product/campaign metadata into deterministic scene-by-scene JSON storyboards (timestamps, visual directions, voiceover cues, camera motion, and aspect ratios such as `16:9` broadcast/TV, `9:16` Reels/Shorts, and `1:1` feed).
- **CLI & Python SDK:** Use directly from the command line or import into existing Flask/FastAPI backends.

## Project Structure

```text
ad-creative-studio-oss/
├── src/
│   └── ad_creative_studio/
│       ├── __init__.py
│       ├── catalog.py       # WooCommerce product normalization & validation
│       ├── ads_builder.py   # Multi-channel ad variant & feed generator
│       ├── storyboard.py    # TV / Video / Animation scene storyboard engine
│       └── cli.py           # Command-line interface
├── examples/
│   └── sample_catalog.json  # Example input payload
├── tests/
│   └── test_pipeline.py     # Pytest unit test suite
├── requirements.txt
└── README.md
