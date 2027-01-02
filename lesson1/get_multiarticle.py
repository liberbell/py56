from newspaper import Article
import newspaper

url = "https://www.itmedia.co.jp/"

website = newspaper.build(url, memoize_articles=False)

for article in website.articles:
    article.download()
    article.parse()
    
    print(article.title, article.url)
    print(article.text)