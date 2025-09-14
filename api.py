import requests
from bs4 import BeautifulSoup
import json

def get_nature_articles():
    url = "https://www.nature.com/"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, 'html.parser')

    articles = []
    # 选择所有文章卡片
    for item in soup.select('article.c-card.c-card--flush'):  
        # 选择标题
        title_elem = item.select_one('h3.c-card__title a')  
        if not title_elem:
            continue
        title = title_elem.text.strip()
        link = "https://www.nature.com" + title_elem['href']
        # 选择摘要
        summary_elem = item.select_one('div.c-card__summary')  
        summary = summary_elem.text.strip() if summary_elem else '暂无摘要'
        articles.append({
            'title': title,
            'summary': summary,
            'link': link,
            'source': 'Nature'
        })
    return articles

# 提供一个接口：访问 /api 就返回 JSON
def main():
    data = {
        "nature": get_nature_articles(),
        # 你可以后续加上 science / cell
    }
    print("Content-Type: application/json")  # 重要！Vercel 会识别这个
    print()  # 空行
    print(json.dumps(data, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()