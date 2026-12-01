# 做實機測試用的預覽版：把目前分支的 index.html 轉成 preview/index.html（放在 main 的 preview/ 資料夾，不影響正式版）
# 用法：python3 tools/make-preview.py 來源index.html 輸出資料夾
#  - 圖示、字型、說明圖片改成讀上一層（../）的檔案
#  - 拿掉 manifest：加到主畫面時開的是預覽網址，不會變成正式版
#  - 不註冊 service worker：預覽版每次都從網路讀最新的
#  - 主畫面名稱改「幾A幾B預覽」，和正式版分得開
#  邀請連結、更新提示都是用目前網址，所以會留在預覽版
import sys, os, re
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=None):
    global s
    c = s.count(a)
    assert c >= 1 and (n is None or c == n), (a, c)
    s = s.replace(a, b)
for f in ['favicon-16.png', 'favicon-32.png', 'favicon-48.png']:
    rep(f'href="{f}"', f'href="../{f}"', 1)
rep('<link rel="apple-touch-icon" sizes="180x180" href="icon-180.png">', '<link rel="apple-touch-icon" sizes="180x180" href="../icon-180.png">', 1)
rep('<link rel="manifest" href="manifest.webmanifest">\n', '', 1)
rep('<meta name="apple-mobile-web-app-title" content="幾A幾B">', '<meta name="apple-mobile-web-app-title" content="幾A幾B預覽">', 1)
rep('src="help/${n}.webp"', 'src="../help/${n}.webp"', 1)
rep('src="icon-180.png"', 'src="../icon-180.png"', 1)
rep("url(Cubic_11.woff2)", "url(../Cubic_11.woff2)")
rep("if('serviceWorker' in navigator&&location.protocol!=='file:')", "if(false&&'serviceWorker' in navigator)", 1)
rep('<title>猜數字：幾A幾B</title>', '<title>（預覽）猜數字：幾A幾B</title>', 1)
# 確認沒有漏掉的相對路徑
left = re.findall(r'(?:src|href)="(?!\.\./|https?:|data:|#|javascript:|\$\{)([^"]+\.(?:png|webp|woff2|webmanifest|js))"', s)
assert not left, left
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))
