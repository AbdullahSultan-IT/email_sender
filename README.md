# News digest by email

A Python script that searches NewsAPI for a topic and emails up to 19 recent English-language articles using Gmail over SMTP with TLS.

## Configuration

Install Requests with `python -m pip install requests`. Set these environment variables in your local shell or secret manager.

| Variable | Purpose |
| --- | --- |
| NEWS_API_KEY | NewsAPI authentication |
| SMTP_USERNAME | Gmail sender address |
| SMTP_APP_PASSWORD | Gmail app password |
| NEWS_RECIPIENT | Destination address |
| NEWS_TOPIC | Optional search term, defaults to Tesla |

Run `python main.py` once to send a digest. If there are no matches, the script exits without sending mail.

[main.py](main.py) retrieves and formats articles. [send_email.py](send_email.py) handles delivery. Keep credentials outside the repository.
