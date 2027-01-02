import newspaper
from newspaper import Article

url1 = "https://www.itmedia.co.jp/mobile/articles/2612/31/news014.html"

article = Article(url1, memoize=False)