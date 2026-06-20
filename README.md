# Amazon Affiliate Automation Pipeline

This is a Python project I built that automates the boring parts of affiliate marketing. It scrapes Amazon's bestseller pages, grabs product info, turns each product into an affiliate link, and then makes a short vertical video out of it — the kind you'd post on TikTok or Instagram.

I built this to practice web scraping, automation, and putting together a real pipeline that goes from raw data to a finished product.

## What it actually does

1. Opens Amazon's bestseller page and pulls out product titles, links, and images
2. Turns each product link into an affiliate link using the ASIN
3. Downloads the product image and builds a short video with a slow zoom effect and a caption on it
4. Sorts the finished videos into a folder, named by date, so they're ready to check and post manually

## Built with

- Python
- Playwright (for scraping the Amazon page)
- MoviePy (for putting the videos together)
- CSV (just used as a simple way to pass data between the scraper and the video maker)
  
## Files

- `product_scraper.py` — scrapes Amazon and saves products + affiliate links to a CSV
- `ai_video_generator.py` — reads the CSV, downloads images, and builds the videos
- `prepare_videos.py` — organizes the finished videos into a dated folder

- ## How to run it

```bash
pip install -r requirements.txt
playwright install chromium

python product_scraper.py
python ai_video_generator.py
python prepare_videos.py
```

## Things I'd add next

- Better captions using an AI API instead of random templates
- Support for other product categories, not just kitchen items
- Maybe hook it up to TikTok's official posting API once I look into the requirements

## A quick note

I'm not auto-posting anything to social media with this — that part is still manual on purpose, since most platforms don't like bots posting for you and I didn't want to risk getting an account banned. Everything here just prepares the content.

---

Built by Haram Hussain while learning Python automation and web scraping.
- - `requirements.txt` — the libraries you need to install
## How to run it

```bash
pip install -r requirements.txt
playwright install chromium

python product_scraper.py
python ai_video_generator.py
python prepare_videos.py
```

## Things I'd add next

- Better captions using an AI API instead of random templates
- Support for other product categories, not just kitchen items
- Maybe hook it up to TikTok's official posting API once I look into the requirements

## A quick note

I'm not auto-posting anything to social media with this — that part is still manual on purpose, since most platforms don't like bots posting for you and I didn't want to risk getting an account banned. Everything here just prepares the content.

---

Built by Haram Hussain while learning Python automation and web scraping.
