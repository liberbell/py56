from newspaper import Article

url = "https://diamond-rm.net/life-career/life/567524/"

article = Article(url, memoize_articles=False)
article.download()
article.parse()

print(article.publish_date)
print(article.authors)
print(article.title)
print(article.text)