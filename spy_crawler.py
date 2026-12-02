#!/usr/bin/env python3
"""
SPY_CRAWLER v1.1.0
HACK WITH SPY
Authorized Website Reconnaissance Tool
"""

import argparse
import json
import time
import sys
from collections import deque
from datetime import datetime, timezone
from urllib.parse import urljoin, urlparse, urldefrag
from urllib.robotparser import RobotFileParser
from html import escape
from pathlib import Path

import requests
from bs4 import BeautifulSoup


VERSION = "1.1.0"
USER_AGENT = "SPY_CRAWLER/1.1.0"
REPORT_DIR = Path("spy_crawler_reports")


BANNER = r"""
 ____  ____  _  _     ___  ____   __   _  _  __    ____
/ ___)(  _ \( \/ )   / __)(  _ \ / _\ / )( \(  )  (  __)
/\___ \ ) __/ )  /   ( (__  )   //    \\ /\ // (_/\ ) _)
(____/(__/  (__/     \___)(__\_)\_/\_/(_/\_)\____/(____)

             SPY_CRAWLER
             HACK WITH SPY
      AUTOMATED WEB RECONNAISSANCE
               VERSION 1.1.0
"""


class SpyCrawler:

    def __init__(self, target, pages, depth, delay, timeout):

        self.target = self.normalize_url(target)
        self.domain = urlparse(self.target).hostname

        self.max_pages = pages
        self.max_depth = depth
        self.delay = delay
        self.timeout = timeout

        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": USER_AGENT
        })

        self.queue = deque([(self.target, 0)])
        self.visited = set()
        self.results = []

        self.robot_parser = RobotFileParser()
        self.robot_parser.set_url(
            urljoin(self.target, "/robots.txt")
        )

        self.robots_available = False

    @staticmethod
    def normalize_url(url):

        url = url.strip()

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        parsed = urlparse(url)

        if not parsed.hostname:
            raise ValueError("Invalid target URL")

        return url.rstrip("/")

    def setup_robots(self):

        print("\n[*] Checking robots.txt...")

        try:
            response = self.session.get(
                self.robot_parser.url,
                timeout=self.timeout
            )

            if response.status_code == 200:

                self.robot_parser.parse(
                    response.text.splitlines()
                )

                self.robots_available = True
                print("[+] robots.txt loaded")

            else:
                print(
                    f"[!] robots.txt returned "
                    f"HTTP {response.status_code}"
                )

        except requests.RequestException as error:

            print(f"[!] robots.txt request failed: {error}")

    def allowed_by_robots(self, url):

        if not self.robots_available:
            # Fail closed when robots.txt cannot be checked.
            return False

        return self.robot_parser.can_fetch(
            USER_AGENT, url
        )

    def is_same_host(self, url):

        parsed = urlparse(url)

        return (
            parsed.scheme in ("http", "https")
            and parsed.hostname == self.domain
        )

    def extract_links(self, page_url, soup):

        links = set()

        for tag in soup.find_all("a", href=True):

            absolute = urljoin(
                page_url,
                tag["href"]
            )

            absolute, _ = urldefrag(absolute)

            if self.is_same_host(absolute):
                links.add(absolute)

        return links

    def crawl_page(self, url, depth):

        if url in self.visited:
            return

        if not self.allowed_by_robots(url):

            print(f"[BLOCKED] robots.txt: {url}")
            self.visited.add(url)
            return

        self.visited.add(url)

        try:

            response = self.session.get(
                url,
                timeout=self.timeout,
                allow_redirects=True
            )

            final_url = response.url

            if not self.is_same_host(final_url):
                print("[BLOCKED] Redirect outside target host")
                return

            content_type = response.headers.get(
                "Content-Type", ""
            )

            record = {
                "url": url,
                "final_url": final_url,
                "status": response.status_code,
                "depth": depth,
                "content_type": content_type,
                "title": "",
                "links": []
            }

            print(
                f"[{response.status_code}] "
                f"Depth {depth}: {url}"
            )

            if (
                "text/html" not in content_type.lower()
                or response.status_code >= 400
            ):

                self.results.append(record)
                return

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            if soup.title:
                record["title"] = (
                    soup.title.get_text(" ", strip=True)
                )

            links = self.extract_links(
                final_url, soup
            )

            record["links"] = sorted(links)

            self.results.append(record)

            if depth < self.max_depth:

                for link in links:

                    if (
                        link not in self.visited
                        and link not in self.queue
                    ):
                        self.queue.append(
                            (link, depth + 1)
                        )

        except requests.RequestException as error:

            print(f"[ERROR] {url}: {error}")

            self.results.append({
                "url": url,
                "status": None,
                "depth": depth,
                "error": str(error)
            })

    def save_reports(self):

        REPORT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        timestamp = datetime.now(
            timezone.utc
        ).strftime("%Y%m%d_%H%M%S")

        data = {
            "tool": "SPY_CRAWLER",
            "version": VERSION,
            "target": self.target,
            "domain": self.domain,
            "generated_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            "pages_scanned": len(self.results),
            "results": self.results
        }

        json_file = REPORT_DIR / (
            f"report_{timestamp}.json"
        )

        html_file = REPORT_DIR / (
            f"report_{timestamp}.html"
        )

        json_file.write_text(
            json.dumps(data, indent=4),
            encoding="utf-8"
        )

        rows = ""

        for item in self.results:

            rows += (
                "<tr>"
                f"<td>{escape(str(item.get('status')))}</td>"
                f"<td>{escape(item.get('url', ''))}</td>"
                f"<td>{escape(item.get('title', ''))}</td>"
                f"<td>{item.get('depth', '')}</td>"
                "</tr>"
            )

        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
        <meta charset="UTF-8">
        <title>SPY_CRAWLER Report</title>
        <style>
        body {{ font-family: Arial; margin: 30px; }}
        h1 {{ color: #b00000; }}
        table {{ border-collapse: collapse; width: 100%; }}
        td, th {{ border: 1px solid #ccc;
        padding: 9px; text-align: left; }}
        th {{ background: #eee; }}
        </style>
        </head>
        <body>
        <h1>SPY_CRAWLER</h1>
        <h3>HACK WITH SPY</h3>
        <p>Target: {escape(self.target)}</p>
        <p>Pages: {len(self.results)}</p>
        <table>
        <tr><th>Status</th><th>URL</th>
        <th>Title</th><th>Depth</th></tr>
        {rows}
        </table>
        </body>
        </html>
        """

        html_file.write_text(
            html_content,
            encoding="utf-8"
        )

        print("\n[+] Reports saved:")
        print(f"[+] {json_file}")
        print(f"[+] {html_file}")

    def run(self):

        print(BANNER)

        print(f"SPY_CRAWLER Version {VERSION}")
        print(f"Target: {self.target}")
        print(f"Authorized scope: {self.domain}")
        print("-" * 55)

        self.setup_robots()

        if not self.robots_available:
            print(
                "\n[!] Cannot verify crawling permissions."
                "\n[!] Stopping safely."
            )
            return

        print("\n[*] Starting crawler...\n")

        try:

            while (
                self.queue
                and len(self.results) < self.max_pages
            ):

                url, depth = self.queue.popleft()

                if url in self.visited:
                    continue

                self.crawl_page(url, depth)

                time.sleep(self.delay)

        except KeyboardInterrupt:

            print("\n[!] Scan interrupted by user.")

        finally:

            self.save_reports()
            self.session.close()

        print("\n========== SCAN SUMMARY ==========")
        print(f"Pages processed: {len(self.results)}")
        print(f"URLs visited: {len(self.visited)}")
        print("SPY_CRAWLER FINISHED")
        print("==================================")


def main():

    parser = argparse.ArgumentParser(
        description="SPY_CRAWLER - Authorized Web Crawler"
    )

    parser.add_argument(
        "-u", "--url",
        required=True,
        help="Authorized target URL"
    )

    parser.add_argument(
        "-p", "--pages",
        type=int,
        default=50
    )

    parser.add_argument(
        "-d", "--depth",
        type=int,
        default=3
    )

    parser.add_argument(
        "--delay",
        type=float,
        default=1.5
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=15
    )

    args = parser.parse_args()

    if (
        args.pages < 1
        or args.depth < 0
        or args.delay < 0
        or args.timeout <= 0
    ):
        parser.error("Invalid numeric argument")

    try:

        crawler = SpyCrawler(
            target=args.url,
            pages=args.pages,
            depth=args.depth,
            delay=args.delay,
            timeout=args.timeout
        )

        crawler.run()

    except ValueError as error:

        print(f"[ERROR] {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()

