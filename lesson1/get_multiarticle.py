from newspaper import Article
import newspaper

url = "https://www.itmedia.co.jp/"

website = newspaper.build(url, memoize_articles=False)

i = 10
for article in website.articles:
    article.download()
    article.parse()
    
    print(article.title, article.url)
    print(article.text, end="\n\n")
    
    if i > 9:
        break
    
    i = i + 1