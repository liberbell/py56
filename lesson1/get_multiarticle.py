from newspaper import Article
import newspaper
import csv
import datetime

url = "https://www.itmedia.co.jp/"

website = newspaper.build(url, memoize_articles=False)

article_list = []
i = 0
for article in website.articles:
    article.download()
    article.parse()
    
    # print("Title: " ,article.title)
    # print("URL: ", article.url)
    # print(article.text, end="\n\n")
    
    article_list.append([str(i), article.title, article.url, article.text])
    
    if i > 9:
        break
    
    i += 1
    
# print(article_list)

csv_header = ["Article Num", "Title", "URL", "Text"]
csv_date = datetime.datetime.today().strftime("%Y%m%d%H")
csv_filename = "itmedia_" + csv_date + ".csv"

with open(csv_filename, "w", errors="ignore") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(csv_header)
    writer.writerows(article_list)