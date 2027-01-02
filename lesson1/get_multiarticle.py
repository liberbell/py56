from newspaper import Article
import newspaper

url = "https://www.itmedia.co.jp/"

website = newspaper.build(url, memoize_articles=False)

i = 0
for article in website.articles:
    article.download()
    article.parse()
    
    print("Title: " ,article.title)
    print("URL: ", article.url)
    print(article.text, end="\n\n")
    
    if i > 9:
        break
    
    i += 1