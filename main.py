import sys
import re
import requests
from bs4 import BeautifulSoup
import pyperclip
import urllib.parse

def main():
    if len(sys.argv) < 2:
        print("使い方: python main.py <URL>")
        sys.exit(1)

    print("Tomoyan's Blog SocialShare Helper v1.0")
    print("(c) 2025 Tomoya Ogawa")
    print("GitHub: https://github.com/ogatomo21/tomoyan-blog-socialshare-helper\n")

    url = sys.argv[1]
    pattern = r'^https?://ogatomo\.net/blog/.*'

    if re.match(pattern, url):
        print("記事の情報を抽出します...")
        try:
            response = requests.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            og_image = soup.find('meta', property='og:image')
            og_title = soup.find('meta', property='og:title')
            if not og_image or not og_image.get('content'):
                print("!!エラー!! OGP画像URLが見つかりませんでした")
                sys.exit(1)
            if not og_title or not og_title.get('content'):
                print("!!エラー!! OGPタイトルが見つかりませんでした")
                sys.exit(1)
        except Exception as e:
            print(f"!!エラー!! OGP情報の取得中にエラーが発生しました: {e}")
            sys.exit(1)
            
        print(f"- 投稿URL: {url}")
        last_part = url.rstrip('/').split('/')[-1]
        print(f"- 記事のパーマリンク: {last_part}")
        print(f"- OGP画像URL: {og_image['content']}")
        print(f"- OGPタイトル: {og_title['content']}")
        print("\n")
        print("SNS投稿用のURLを生成します...\n")

        TWITTER_URL = f"{url}?utm_source=twitter&utm_medium=notice&utm_campaign={last_part}"
        TWITTER_TEXT = "ブログ記事を投稿しました！\n\n" \
                f"{og_title['content']}\n" \
                f"{TWITTER_URL}"
        TWITTER_ENCODED = urllib.parse.quote(TWITTER_TEXT)

        INSTAGRAM_URL = f"{url}?utm_source=instagram&utm_medium=notice&utm_campaign={last_part}"
        INSTAGRAM_TEXT = "ブログ記事を投稿しました！\n\n" \
                f"{og_title['content']}\n" \
                f"{INSTAGRAM_URL}"

        print(f"X(旧Twitter)投稿用URL: https://twitter.com/intent/tweet?text={TWITTER_ENCODED}")
        print("\n")

        print("Instagram投稿用URL: https://www.instagram.com/")
        print("\n")
        
        pyperclip.copy(INSTAGRAM_TEXT)
        print("Instagram投稿用テキストをクリップボードにコピーしました。")
    else:
        print("エラー: URLは http(s)://ogatomo.net/blog/ で始まる必要があります")
        sys.exit(1)

if __name__ == "__main__":
    main()
