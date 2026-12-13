import os
from email.message import EmailMessage

import requests

from send_email import send_email


def main():
    topic = os.getenv("NEWS_TOPIC", "Tesla")
    response = requests.get(
        "https://newsapi.org/v2/everything",
        headers={"X-Api-Key": os.environ["NEWS_API_KEY"]},
        params={"q": topic, "sortBy": "publishedAt", "language": "en", "pageSize": 19},
        timeout=20,
    )
    response.raise_for_status()
    stories = [
        "\n".join(filter(None, [item["title"], item.get("description"), item.get("url")]))
        for item in response.json()["articles"] if item.get("title")
    ]
    if not stories:
        print("No matching articles.")
        return

    message = EmailMessage()
    message["Subject"] = f"News digest | {topic}"
    message["From"] = os.environ["SMTP_USERNAME"]
    message["To"] = os.environ["NEWS_RECIPIENT"]
    message.set_content("\n\n".join(stories))
    send_email(message.as_bytes())


if __name__ == "__main__":
    main()
