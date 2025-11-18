import requests
import send_email as se

topic = "tesla"
api_key = "c4ad9e4bb4934f95adfafbeb6a156973"

url = f"https://newsapi.org/v2/everything?q={topic}&from=2025-10-18&sortBy=publishedAt&apiKey=c4ad9e4bb4934f95adfafbeb6a156973&language=en"

request = requests.get(url)
context = request.json()
massage = ""

for article in context['articles'][:19]:
    if article['title'] is not None:
        massage += "subject : today news\n" + article['title'] + "\n" + article['description'] + "\n" + article['url'] + 2*"\n"
        
        
massage = massage.encode('utf-8')
se.send_email(massage)
