# CodexLab traditional_chinese

這是 [CodexLab](https://github.com/pavlinhristov/CodexLab) 的繁體中文版本（traditional_chinese），供 Codex 工作坊使用。想參考原版，可以前往上述連結。

你會用 Codex 探索程式碼、重現並修正錯誤、新增功能，最後審查差異並提交修改。專案是一個使用 FastAPI 建立的任務管理 API，資料儲存在本機 JSON 檔案，不需要另外安裝資料庫。

## 練習方式

請把每個任務交給 Codex 執行，再檢查它的說明、程式碼差異及驗證結果。

- 先請 Codex 調查程式碼，再修改。
- 修正前先重現問題，修正後重新測試。
- 提交前審查差異，確認只包含預期的變更。

## 準備工具

- Git。
- Python 3.11 或更新版本。
- 可使用 Codex 的環境。
- GitHub 帳號，用於建立自己的 Fork。

## 取得專案

本版本儲存庫：[CodexLab_traditional_chinese](https://github.com/samliao-openai/CodexLab_traditional_chinese)。

### Fork 到自己的 GitHub

1. 在講師提供的 traditional_chinese 版本儲存庫頁面按 **Fork**，選擇自己的帳號並建立副本。
2. 到自己的 Fork 頁面按 **Code**，複製 HTTPS 網址。
3. 將下方 `YOUR_FORK_URL` 換成剛複製的網址，在尚未有 `CodexLab` 子資料夾的位置執行：

```bash
git clone "YOUR_FORK_URL" CodexLab
cd CodexLab
git remote -v
```

確認 `origin` 顯示的是自己的 GitHub 帳號與 Fork。

`origin` 是遠端儲存庫的名稱。clone 自己的 Fork 後，`origin` 就指向自己的 Fork；它不代表原作者的儲存庫。若另外設定 `upstream`，通常用來指向來源儲存庫。[GitHub 官方說明](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/configuring-a-remote-repository-for-a-fork)

## 專案結構

```text
CodexLab/
├── README.md
├── .gitignore
├── requirements.txt
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── service.py
│   └── store.py
└── data/
    └── tasks.json
```

| 檔案 | 用途 |
| --- | --- |
| `app/main.py` | 定義 API 路由、接收查詢參數並呼叫服務層。 |
| `app/schemas.py` | 定義請求與回應的資料格式及驗證規則。 |
| `app/service.py` | 處理任務查詢、建立及完成等業務邏輯。 |
| `app/store.py` | 讀取與寫入 JSON 資料檔。 |
| `data/tasks.json` | 儲存範例任務。 |
| `requirements.txt` | 列出 Python 相依套件。 |
| `.gitignore` | 排除虛擬環境、快取等不需要提交的檔案。 |

## 啟動開發環境

用 Codex 開啟專案資料夾，貼上這段提示詞：

> 請設定這個儲存庫的開發環境。建立虛擬環境、安裝相依套件，並啟動 FastAPI 應用程式，讓我們在練習過程中持續測試。告訴我你執行了哪些指令，以及伺服器是否成功啟動。

macOS 或 Linux 的指令：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Windows PowerShell 的指令：

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

保留啟動伺服器的終端機，再開另一個終端機測試。修改程式後，伺服器會自動重新載入。

- 健康檢查：<http://127.0.0.1:8000/health>
- 任務列表：<http://127.0.0.1:8000/tasks>
- API 互動文件：<http://127.0.0.1:8000/docs>

以下範例使用 `curl`；Windows PowerShell 請使用 `curl.exe`。

## 任務一：了解程式碼

請先調查，不修改檔案。可以使用這些提示詞：

- 「請用簡單的文字說明這個專案主要做什麼，以及如何儲存資料。」
- 「假設我剛加入團隊，10 分鐘內就要開始工作，請介紹架構、資料夾結構及關鍵檔案。」
- 「請追蹤 GET /tasks 的資料流，從 API 路由一路說明到資料儲存層。」
- 「哪個檔案負責請求驗證？哪個檔案包含業務邏輯？」

## 任務二：重現並修正錯誤

起始版本包含兩個供課堂練習的錯誤。請依序完成重現、診斷、修正、審查差異與驗證。

### 錯誤 A：狀態篩選

```bash
curl "http://127.0.0.1:8000/tasks"
curl "http://127.0.0.1:8000/tasks?status=open"
```

第一個請求應回傳所有任務；第二個應只回傳 `open` 任務。起始版本的篩選結果不正確。

> 請重現 GET /tasks 的狀態篩選錯誤，說明成因、實作修正，並重新執行請求驗證結果。

### 錯誤 B：完成狀態未持久化

```bash
curl -X POST "http://127.0.0.1:8000/tasks/1/complete"
curl "http://127.0.0.1:8000/tasks/1"
```

第一個請求看起來成功，但另一次 GET 仍應能讀到 `done` 狀態及完成時間。起始版本沒有正確保存完成狀態。

> 請重現將任務標為完成後狀態未持久化的錯誤，診斷根本原因、實作修正，並驗證任務之後仍維持完成狀態。

## 任務三：新增搜尋功能

請為 `GET /tasks` 實作選用的 `q` 關鍵字搜尋篩選條件，採用精簡、清楚的實作方式。

需求：

1. 不區分大小寫。
2. 回傳符合 `q` 搜尋條件的任務。
3. 搜尋能搭配 `status` 狀態篩選條件。
4. 省略 `q` 時，維持原有行為。

預期行為範例：

```bash
curl "http://127.0.0.1:8000/tasks?q=launch"
curl "http://127.0.0.1:8000/tasks?status=open&q=plan"
curl "http://127.0.0.1:8000/tasks?q=hi"
```

> 請為 GET /tasks 實作 q 搜尋篩選條件，依照上述需求使用最精簡、清楚的方式，並驗證單獨搜尋、搭配狀態及省略 q 的行為。

## 任務四：審查並提交修改

先請 Codex 檢查 `data/tasks.json` 是否只是因為測試 API 而變更。確認後，再還原不應提交的測試資料，保留預期的程式與文件修改。

### 驗證修正與搜尋

在已啟用的 Python 虛擬環境中，從專案根目錄執行下列指令。列表測試使用固定的測試資料，完成任務的測試會讀寫暫存 JSON 檔案。

```bash
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```

使用原始範例資料時，可用下表核對 `GET /tasks` 的回應。

| 查詢條件 | 預期任務 ID | 驗證重點 |
| --- | --- | --- |
| 省略所有參數 | 1、2、3、4 | 回傳全部任務 |
| `status=open` | 1、3、4 | 只回傳未完成任務 |
| `status=done` | 2 | 只回傳已完成任務 |
| `q=launch` 或 `q=LAUNCH` | 1 | 搜尋不分大小寫 |
| `q=shared` | 4 | 關鍵字只出現在描述中 |
| `q=hi` | 4 | 只比對標題和描述中的部分文字，排除僅在 `priority=high` 命中的任務 |
| `status=open&q=plan` | 3 | 同時符合狀態與關鍵字 |

手動呼叫 `POST /tasks/{id}/complete` 會將 `done` 和 UTC 完成時間寫入 `data/tasks.json`。再次呼叫 `GET /tasks/{id}` 時，`status` 與 `completed_at` 應與完成請求的回應一致。

### 審查提交範圍

> 請審查修改差異，確認修正與搜尋功能已完成。檢查是否需要還原測試造成的資料變動，並在我核准差異後建立提交。

```bash
git checkout -b codex/lab-fixes
git status
git diff
```

審查確認後：

```bash
git add -- app/service.py tests/test_task_status.py tests/test_task_completion.py requirements-test.txt README.md
git diff --cached --stat
git diff --cached -- data/tasks.json
```

確認暫存區只包含預期的檔案，且最後一個指令沒有輸出，再建立提交。

```bash
git commit -m "Fix task bugs and add search filter"
```

做到本機提交即可完成這個任務，不必推送到 GitHub。

### 選用：推送到自己的 Fork

推送前，先檢查遠端：

```bash
git remote -v
```

確認 `origin` 的 push 網址屬於自己的 Fork，再執行：

```bash
git push -u origin codex/lab-fixes
```

這會把 `codex/lab-fixes` 分支推送到自己的 Fork，不會直接修改講師或原作者儲存庫的 `main`。若 `origin` 指向別人的儲存庫，先修正目的地再推送。

課堂練習不要求對來源儲存庫提出 Pull Request。

## 完成前的驗證

請 Codex 執行並整理以下檢查：

- 應用程式能啟動，`/health` 回傳 `{"status":"ok"}`。
- `status=open` 只回傳未完成任務；`status=done` 只回傳已完成任務。
- 將任務標為完成後，另一次 GET 仍顯示 `done` 與完成時間。
- 搜尋不區分大小寫，能搭配狀態篩選，省略 `q` 時維持原有行為。
- 最終提交只包含預期的修改。

記下測試指令、回應結果與提交的 SHA，作為課堂練習紀錄。
