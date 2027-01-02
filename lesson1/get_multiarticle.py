from newspaper import Article
import newspaper

url = "https://diamond-rm.net/"

articles = newspaper.build(url, memoize_articles=False)

for article in articles:
    article.download()
    article.parse()
    
    print(article.title, article.url)