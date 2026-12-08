# 作業五：認識 CI/CD 與 GitHub Actions

## 作業目標

請自行查資料，了解 CI/CD 的用途，以及 GitHub Actions 需要哪些檔案、如何設定與查看執行結果。請用自己的話整理，確保能說明每一項設定的用途。

**本次為資料查詢與觀念整理，不要求建立 Repository、實際執行 workflow、修改程式、部署網站或測試其他系統。**

**繳交期限：由學長另行公告。**

## 一、認識 CI/CD

請回答以下問題：

1. CI（Continuous Integration，持續整合）是什麼？它想解決開發過程中的哪些問題？
2. CD 中的 Continuous Delivery（持續交付）與 Continuous Deployment（持續部署）有什麼差別？上線前是否需要人工決定？
3. 自動化測試、建置與部署分別在做什麼？測試通過是否等於已經部署成功？
4. 以先前的 Flask 作品管理系統為例，用文字或箭頭圖說明「修改程式 → 推送 GitHub → 自動檢查 → 部署」的流程，並指出哪些步驟屬於 CI、哪些屬於 CD。

## 二、認識 GitHub Actions

請查詢並說明：

1. GitHub Actions 是什麼？和 GitHub Repository 有什麼關係？除了部署，還可以用來做什麼？
2. Workflow、event、job、step、runner 分別代表什麼？它們如何組成一個自動化流程？
3. `push`、`pull_request`、`workflow_dispatch` 分別在什麼情況下觸發？手動執行需要哪些條件？
4. 使用 Actions 是否一定要另外建立新的 Repository？既有專案要加入 Actions，可以怎麼做？
5. Workflow 在哪裡執行？為什麼不能假設它能直接使用自己電腦上的 Python、套件或資料庫？

## 三、需要哪些檔案？如何設定？

請整理下列問題，不需要真的在 Repository 建立檔案：

1. Workflow 設定檔要放在專案的哪個目錄？使用什麼格式與副檔名？檔名一定要叫 `ci.yml` 嗎？
2. YAML 的縮排有什麼用途？設定檔格式錯誤可能造成什麼結果？
3. 說明 `name`、`on`、`jobs`、`runs-on`、`steps`、`uses`、`run` 與 `with` 的用途，並區分哪些是基本結構、哪些依需求使用。
4. `uses` 和 `run` 有什麼差別？為什麼常見範例需要取得 Repository 程式碼，以及設定 Python 執行環境？
5. 以 Python／Flask 專案為例，除了 workflow 檔，安裝套件與執行測試還需要哪些專案檔案或指令？請區分「GitHub Actions 規定的檔案」與「專案自行使用的檔案」，例如套件清單及測試程式。
6. 如果流程需要密碼或 token，應如何設定及引用 Secrets？為什麼不應直接寫進 YAML 或提交到 Repository？

## 四、找一份簡單範例並解讀

請從官方文件或教學找一份簡單的 GitHub Actions YAML 範例，貼上來源連結，並擷取你要解說的設定片段。建議選擇 Python 安裝套件與執行測試的範例，不必找完整部署流程。

請依照範例說明：

- 檔案應放在哪個路徑。
- 什麼事件會觸發，是否有限定分支。
- 使用哪種 runner，以及各個 step 的執行內容。
- 用了哪些現成 action、哪些命令，需要哪些專案檔案配合。
- 若要套用到自己的 Flask 專案，哪些路徑、版本或測試指令需要調整。

**本次只需閱讀與解釋，不要求實際跑成功。** 如果範例沒有測試、部署或其他步驟，請如實註明，不要把未包含的功能當成已完成。

## 五、如何查看結果與排查問題？

請查資料回答：

1. 檔案提交到 GitHub 後，要從哪裡查看 workflow 的執行紀錄、各個 job／step，以及 log？
2. 如果 workflow 完全沒有執行，你會先檢查哪些設定？
3. 如果安裝套件失敗或測試失敗，你會如何從 log 找出原因？
4. 如果需要讓「測試通過後才執行部署」，應如何安排工作順序與依賴關係？只把測試與部署寫成兩個 job，是否就能保證先後順序？

## 六、繳交內容

請將以下內容一起交給學長，直接傳文字、交文件或製作簡報皆可：

1. 第一至三部分及第五部分的問題回答。
2. 一份 workflow 範例的來源、設定片段與解說。
3. 實際參考的資料連結。

不限制字數或頁數，能講清楚即可，不必製作長篇報告。可以使用 AI 協助查詢與理解，但須查證並用自己的話整理，不能只貼 AI 回答或整篇教學。學長可能請你指出範例中的觸發條件，或解釋某個 step 為什麼需要。

## 參考資料

- [GitHub Actions 基本觀念](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [Workflow YAML 語法與設定](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

可以使用其他官方文件或教學；參考資料應對應自己實際閱讀及引用的內容。
