# 猜數字：幾A幾B

和朋友連線猜數字的手機網頁遊戲，也能一個人打魔王。

- 開始玩：<https://kenchen0728.github.io/1A2B/>
- 可以加到手機主畫面或安裝到電腦，遊戲裡的「？ 說明 → 加到主畫面」有各裝置的做法。
- 遇到問題：首頁最下面有版本號和「意見回饋」。

## 使用範圍

© 2026 Ken Chen。採用 [PolyForm Noncommercial License 1.0.0](LICENSE)：可以免費使用、修改和分享，不可用於商業用途。想用在商業用途請先聯絡作者。

## 第三方授權

- 像素字型「俐方體11號」Cubic 11，Copyright (c) 2022-2025 ACh、Copyright (c) 2022 Cubic 11 Project Authors，SIL Open Font License 1.1，見 `Cubic_11-LICENSE.txt`。
- Firebase JavaScript SDK，Apache License 2.0。

## 修改之後

先開 `node tools/server.js`（本機假後端，不會動到正式資料），再跑 `tools/` 裡的 `test-*.js`：

- `test-flows`、`test-join`、`test-arena` 等：遊戲流程
- `test-fit`（`FIT=1`）：手機各畫面一屏放得下
- `test-audit`：16 種尺寸走過每個畫面，量按鈕太小、字太小、被蓋住、對比不夠、橫放要捲
- `test-nav`：返回鍵、Esc、往下滑、更新視窗、主動抓資料的次數

要退回上一版：把備份分支（`backup-before-日期`）的檔案蓋回 `main`，版本號再加一。
