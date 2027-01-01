from newspaper import Article

url = "https://diamond-rm.net/life-career/life/567524/"

article = Article(url, memoize_articles=False)

print(article)