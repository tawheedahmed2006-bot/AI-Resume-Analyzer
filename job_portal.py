
import json
import re
import requests

from bs4 import BeautifulSoup


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def find_job_posting(data):
    if isinstance(data, list):
        for item in data:
            result = find_job_posting(item)
            if result:
                return result

    elif isinstance(data, dict):

        schema_type = data.get("@type", "")

        if isinstance(schema_type, list):
            is_job = "JobPosting" in schema_type
        else:
            is_job = schema_type == "JobPosting"

        if is_job:
            return data

        graph = data.get("@graph")

        if graph:
            result = find_job_posting(graph)
            if result:
                return result

    return None


def extract_job_description(url):

    if not url.startswith(("http://", "https://")):
        return None

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
        )
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # First, look for structured JobPosting data

        for script in soup.find_all(
            "script",
            type="application/ld+json"
        ):

            try:

                data = json.loads(script.string or script.get_text())

                job = find_job_posting(data)

                if job:

                    description = job.get(
                        "description",
                        ""
                    )

                    description_soup = BeautifulSoup(
                        description,
                        "html.parser"
                    )

                    description = clean_text(
                        description_soup.get_text(
                            separator=" ",
                            strip=True
                        )
                    )

                    if len(description) >= 100:
                        return description

            except (json.JSONDecodeError, TypeError):
                continue

        # Next, check common job description sections

        selectors = [
            '[itemprop="description"]',
            '#job-description',
            '.job-description',
            '.jobDescription',
            '.description__text',
            'main article',
            'article',
            'main'
        ]

        for selector in selectors:

            element = soup.select_one(selector)

            if element:

                description = clean_text(
                    element.get_text(
                        separator=" ",
                        strip=True
                    )
                )

                if len(description) >= 100:
                    return description

        # Finally, try the complete visible page text

        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "noscript"
        ]):

            element.decompose()

        page_text = clean_text(
            soup.get_text(
                separator=" ",
                strip=True
            )
        )

        if len(page_text) >= 200:
            return page_text

        return None

    except requests.RequestException:
        return None

    except Exception:
        return None
