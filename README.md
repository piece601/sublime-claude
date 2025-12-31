# Claude AI for Sublime Text

直接調用 Anthropic API 的 Sublime Text 插件，為你的編碼提供 AI 輔助。

## ✨ 功能

- **代碼解釋** - 選中代碼，讓 Claude 解釋它的作用
- **代碼重構** - 獲得重構建議
- **代碼審查** - 讓 Claude 審查你的代碼，找出潛在問題
- **生成測試** - 自動生成單元測試
- **生成文檔** - 為函數和類生成 docstring
- **AI 問答** - 隨時向 Claude 提問

## 🚀 快速開始

### 1. 安裝插件

```bash
cd ~/Library/Application\ Support/Sublime\ Text/Packages/
git clone git@github.com:piece601/sublime-claude.git sublime-claude
```

### 2. 設定 API Key

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

將此行加入你的 `~/.bashrc` 或 `~/.zshrc`

### 3. 重啟 Sublime Text

### 4. 開始使用！

選中一段代碼 → 右鍵 → `Claude AI` → 選擇功能

## 📋 所有命令

### 命令面板（`Cmd+Shift+P`）

| 命令 | 功能 |
|------|------|
| `Claude: Explain Code` | 解釋選中的代碼 |
| `Claude: Refactor Code` | 重構建議 |
| `Claude: Review Code` | 代碼審查 |
| `Claude: Generate Tests` | 生成測試 |
| `Claude: Generate Docstring` | 生成文檔字符串 |
| `Claude: Ask Question` | 向 Claude 提問 |
| `Claude: Configure API Key` | 配置 API Key |

### 菜單

**Edit → Claude AI** 包含所有功能

### 使用範例

#### 解釋代碼
1. 選中一段代碼
2. Command Palette → `Claude: Explain Code`
3. 或：Edit → Claude AI → Explain Code
4. 結果顯示在底部面板

#### 向 Claude 提問
1. Command Palette → `Claude: Ask Question`
2. 輸入你的問題
3. 如果有選中代碼，會作為上下文發送

## ⚙️ 配置

### API Key

**選項 1: 環境變數（推薦）**
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

**選項 2: 設定文件**

`Preferences → Package Settings → Claude → Settings`

```json
{
  "api_key": "sk-ant-..."
}
```

### 自訂模型

```json
{
  "model": "claude-opus-4-5-20251101",  // 最強大
  "max_tokens": 8192,
  "temperature": 0.8
}
```

## 🎯 實際使用場景

### 場景 1: 理解遺留代碼
```python
# 選中這段複雜的代碼
def complex_function():
    # ...
```
→ `Claude: Explain Code` → 獲得清晰解釋

### 場景 2: 改進代碼質量
```python
# 選中需要優化的代碼
def inefficient_code():
    # ...
```
→ `Claude: Refactor Code` → 獲得優化建議

### 場景 3: 快速生成測試
```python
# 選中要測試的函數
def calculate_total(items):
    # ...
```
→ `Claude: Generate Tests` → 自動生成完整測試

### 場景 4: 代碼審查
打開任何文件 → `Claude: Review Code` → 獲得專業審查意見

## 📊 與其他工具對比

| 功能 | GitHub Copilot | Claude AI | Cursor |
|------|---------------|-----------|--------|
| 代碼補全 | ✅ 自動 | ❌ | ✅ 自動 |
| 代碼解釋 | 有限 | ✅ 詳細 | ✅ |
| 代碼審查 | ❌ | ✅ | ✅ |
| 對話功能 | ✅ | ✅ | ✅ |
| 自託管 | ❌ | ✅ (API) | ❌ |
| 費用 | 訂閱制 | 按使用量 | 訂閱制 |

## 🔧 架構

```
Sublime Text
    ↓
Claude Plugin (這個插件)
    ↓
Anthropic API (直接調用)
    ↓
Claude AI
```

**不依賴 LSP**，直接使用 Anthropic API，更簡單更可靠。

## 💡 提示和技巧

### 提示 1: 提供上下文
選中相關代碼作為上下文，再使用 `Ask Question`

### 提示 2: 迭代改進
- 先 `Explain Code` 理解
- 再 `Refactor Code` 改進
- 最後 `Review Code` 檢查

### 提示 3: 調整 Temperature
- 代碼解釋/審查：`temperature: 0.3` (更精確)
- 創意建議/重構：`temperature: 0.8` (更多樣)

## ❓ 常見問題

### Q: 需要網路連接嗎？
A: 是的，需要連接到 Anthropic API

### Q: API 費用如何？
A: 按 tokens 計費，詳見 [Anthropic 定價](https://www.anthropic.com/pricing)

### Q: 支援哪些語言？
A: 所有編程語言！Claude 是多語言的。

### Q: 數據安全嗎？
A: 代碼通過 HTTPS 發送到 Anthropic API。參考 [Anthropic 隱私政策](https://www.anthropic.com/privacy)

### Q: 可以離線使用嗎？
A: 不可以，需要調用 API

## 🐛 故障排除

### 問題: "ANTHROPIC_API_KEY not set"
**解決：**
```bash
# 設定環境變數
export ANTHROPIC_API_KEY="sk-ant-..."

# 重啟 Sublime Text
```

### 問題: "API Error (401)"
**解決：**
- 檢查 API key 是否正確
- 確認 key 以 `sk-ant-` 開頭
- 在 console.anthropic.com 驗證 key 是否有效

### 問題: 沒有回應
**解決：**
- 檢查網路連接
- 查看 Sublime Text Console (`Ctrl+` ` `)
- 檢查 API key 額度

## 📚 更多資源

- [Anthropic API 文檔](https://docs.anthropic.com/)
- [Claude 模型介紹](https://www.anthropic.com/claude)
- [GitHub 倉庫](https://github.com/piece601/sublime-lsp-claude)

## 🤝 貢獻

歡迎貢獻！請：
1. Fork 這個倉庫
2. 創建功能分支
3. 提交 Pull Request

## 📝 授權

MIT License

## 🎉 開始使用

現在你有一個強大的 AI 助手在 Sublime Text 中！

試試選中一段代碼，然後：
- `Edit → Claude AI → Explain Code`

看看 Claude 如何幫助你理解和改進代碼！

---

**注意：** 這個插件直接調用 Anthropic API，不是 LSP 服務器。如果你需要標準的代碼智能（自動補全、跳轉定義等），請使用對應語言的 LSP 插件（LSP-pyright, LSP-typescript 等）。
