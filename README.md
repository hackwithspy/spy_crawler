<p align="center">
  <img src="spy_crawler_banner.png"
       alt="spy_crawler_banner.png"
       width="100%">
</p>
<p>

<h1 align="center">🕷️ SPY_CRAWLER</h1>

<h3 align="center">Automated Web Reconnaissance & Intelligent Website Crawler</h3>

<p align="center">
  <b>HACK WITH SPY</b><br>
  Think Like a Hacker. Defend Like a Professional.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Platform-Kali%20Linux-red">
  <img src="https://img.shields.io/badge/License-MIT-green">
  <img src="https://img.shields.io/badge/Version-1.1.0-orange">
  <img src="https://img.shields.io/badge/Status-Development-yellow">
</p>


### HACK WITH SPY
**Automated Web Reconnaissance Tool**

SPY_CRAWLER is a Python-based web crawler designed for authorized website reconnaissance, internal link discovery, page analysis, and structured reporting.

## Features

- Automated website crawling
- Internal URL discovery
- robots.txt compliance
- Configurable crawling depth
- Custom page limits
- Request timeout handling
- Duplicate URL prevention
- HTTP status collection
- HTML and JSON reports
- Graceful interruption handling

## Requirements

- Python 3.10+
- Kali Linux / Debian / Ubuntu
- Internet connection
- Requests
- BeautifulSoup4

## Installation

Clone the repository:

```bash
git clone https://github.com/hackwithspy/SPY_CRAWLER.git
cd SPY_CRAWLER
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Basic scan:

```bash
python3 spy_crawler.py -u https://example.com
```

Advanced configuration:

```bash
python3 spy_crawler.py \
-u https://example.com \
-p 200 \
-d 5 \
--delay 1.5 \
--timeout 20
```

## Arguments

| Argument | Description |
|---|---|
| -u | Target URL |
| -p | Maximum pages |
| -d | Crawling depth |
| --delay | Delay between requests |
| --timeout | Request timeout |

## Reports

Reports are generated inside:

```text
spy_crawler_reports/
```

Available formats:

- JSON report
- HTML report

## Project Structure

```text
SPY_CRAWLER/
├── spy_crawler.py
├── requirements.txt
├── README.md
├── LICENSE
├── SECURITY.md
├── CONTRIBUTING.md
└── .gitignore
```

## Legal Disclaimer

SPY_CRAWLER is intended for authorized security testing, educational purposes, and website reconnaissance.

Only scan websites you own or have explicit permission to assess.

Respect robots.txt, website terms, rate limits, and applicable laws.

The author is not responsible for unauthorized or illegal use of this software.

## 👨‍💻 Developer

- **GitHub:** [@hackwithspy](https://github.com/hackwithspy)
- **Instagram:** [@hacked_with_spy_](https://www.instagram.com/hacked_with_spy_/)
- **Project:** [SPY_CRAWLER](https://github.com/hackwithspy/spy_crawler



⭐ If you find this project useful, consider starring the repository.

