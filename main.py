import requests
import send_email as se


api_key = "c4ad9e4bb4934f95adfafbeb6a156973"

url = "https://newsapi.org/v2/everything?q=tesla&from=2025-10-18&sortBy=publishedAt&apiKey=c4ad9e4bb4934f95adfafbeb6a156973"

request = requests.get(url)
context = request.json()
massage = ""

for article in context['articles']:
    if article['title'] is not None:
        massage += article['title'] + "\n" + article['description'] + "\n\n"
        
        
massage = massage.encode('utf-8')
se.send_email(massage)
