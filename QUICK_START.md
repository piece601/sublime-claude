# Claude AI 快速入門指南

5 分鐘快速上手 Claude AI for Sublime Text！

## 🚀 快速安裝（3 步驟）

### 1️⃣ 安裝 Package

```bash
# macOS
cd ~/Library/Application\ Support/Sublime\ Text/Packages/
git clone git@github.com:piece601/sublime-lsp-claude.git LSP-claude

# Windows
cd %APPDATA%\Sublime Text\Packages\
git clone git@github.com:piece601/sublime-lsp-claude.git LSP-claude

# Linux
cd ~/.config/sublime-text/Packages/
git clone git@github.com:piece601/sublime-lsp-claude.git LSP-claude
```

### 2️⃣ 設定 API Key

```bash
# macOS/Linux (bash)
echo 'export ANTHROPIC_API_KEY="sk-ant-..."' >> ~/.bashrc
source ~/.bashrc

# macOS/Linux (zsh)
echo 'export ANTHROPIC_API_KEY="sk-ant-..."' >> ~/.zshrc
source ~/.zshrc

# Windows PowerShell
[System.Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', 'sk-ant-...', 'User')

# Windows CMD
setx ANTHROPIC_API_KEY "sk-ant-..."
```

### 3️⃣ 重啟 Sublime Text

關閉並重新開啟 Sublime Text。完成！

---

## ✅ 驗證安裝

### 測試基本功能

1. 開啟任何程式碼檔案
2. 選中一段代碼
3. `Cmd+Shift+P` → `Claude: Explain Code`
4. 查看底部面板的回應

✅ 如果看到 Claude 的解釋，安裝成功！

---

## 🎯 常用功能

### 1. 解釋代碼

**步驟：**
1. 選中代碼
2. `Cmd+Shift+P` → `Claude: Explain Code`
3. 查看解釋

**或：** 右鍵 → `Claude AI` → `Explain Code`

### 2. 代碼重構

**步驟：**
1. 選中需要改進的代碼
2. `Cmd+Shift+P` → `Claude: Refactor Code`
3. 查看重構建議

### 3. 代碼審查

**步驟：**
1. 開啟檔案（或選中代碼）
2. `Cmd+Shift+P` → `Claude: Review Code`
3. 查看審查結果

### 4. 生成測試

**步驟：**
1. 選中要測試的函數
2. `Cmd+Shift+P` → `Claude: Generate Tests`
3. 查看生成的測試代碼

### 5. 生成文檔

**步驟：**
1. 選中函數或類
2. `Cmd+Shift+P` → `Claude: Generate Docstring`
3. 查看生成的文檔字符串

### 6. 向 Claude 提問

**步驟：**
1. 可選：選中相關代碼作為上下文
2. `Cmd+Shift+P` → `Claude: Ask Question`
3. 輸入問題
4. 查看回答

---

## 📋 所有命令

### 命令面板（`Cmd+Shift+P`）

| 命令 | 功能 | 需要選中代碼 |
|------|------|------------|
| `Claude: Explain Code` | 解釋代碼 | 是 |
| `Claude: Refactor Code` | 重構建議 | 是 |
| `Claude: Review Code` | 代碼審查 | 否* |
| `Claude: Generate Tests` | 生成測試 | 是 |
| `Claude: Generate Docstring` | 生成文檔 | 是 |
| `Claude: Ask Question` | 向 Claude 提問 | 否* |
| `Claude: Configure API Key` | API Key 設定說明 | 否 |

\* 可選：可以選中代碼作為上下文，也可以處理整個檔案

### 菜單訪問

**Edit → Claude AI** 包含所有功能

---

## ⚙️ 基本設定

### 開啟設定

`Preferences` → `Package Settings` → `Claude` → `Settings`

### 常用設定

```json
{
  "model": "claude-sonnet-4-5-20250929",  // 預設模型
  "max_tokens": 4096,                     // 最大回應長度
  "temperature": 0.7                      // 創意程度 (0.0-1.0)
}
```

### 更改模型

```json
{
  "model": "claude-opus-4-5-20251101"  // 更強大的模型
}
```

**可用模型：**
- `claude-opus-4-5-20251101` - 最強大，適合複雜任務
- `claude-sonnet-4-5-20250929` - 平衡，推薦日常使用
- `claude-haiku-4-5-20250929` - 最快、最便宜，適合簡單任務

### 調整創意程度

```json
{
  "temperature": 0.3  // 精確、確定性高
  // 或
  "temperature": 0.8  // 創意、多樣性高
}
```

---

## 🔍 故障排除

### ❌ "ANTHROPIC_API_KEY not set"

**檢查環境變數：**
```bash
# macOS/Linux
echo $ANTHROPIC_API_KEY

# Windows PowerShell
$env:ANTHROPIC_API_KEY
```

**解決方法：**
1. 確認環境變數已設定
2. 重啟 Sublime Text
3. 如果仍失敗，使用設定文件方法（見下方）

**設定文件方法：**
```json
{
  "api_key": "sk-ant-..."
}
```

⚠️ 注意：此方法將 API key 以明文儲存，只在測試時使用。

### ❌ "API Error (401): Invalid API key"

**檢查：**
1. API key 是否正確
2. Key 是否以 `sk-ant-` 開頭
3. 是否有多餘空格或引號
4. 在 [console.anthropic.com](https://console.anthropic.com/) 驗證 key 是否有效

### ❌ 沒有回應

**檢查步驟：**
1. 開啟 Console (`Ctrl+` `)
2. 查看錯誤訊息
3. 檢查網路連接
4. 檢查 API 額度（console.anthropic.com）

### ❌ "Connection timeout"

**解決方法：**
- 檢查網路連接
- 檢查防火牆設定
- 檢查代理設定

---

## 💡 使用技巧

### 技巧 1: 提供上下文

選中相關代碼再使用 `Ask Question`，會得到更準確的答案。

### 技巧 2: 迭代改進工作流程

1. `Explain Code` - 理解代碼
2. `Refactor Code` - 獲得改進建議
3. `Review Code` - 檢查潛在問題
4. `Generate Tests` - 確保品質

### 技巧 3: 根據任務調整溫度

**精確任務（temperature: 0.3）：**
- 代碼解釋
- 代碼審查
- 生成文檔

**創意任務（temperature: 0.8）：**
- 重構建議
- 解決方案探索
- 設計討論

---

## 🎯 實際場景

### 場景 1: 理解遺留代碼

```python
# 選中這段複雜的代碼
def complex_legacy_function():
    # 100 行難懂的邏輯
    pass
```

→ `Claude: Explain Code` → 獲得清晰解釋

### 場景 2: 改進代碼質量

```python
# 選中需要優化的代碼
def inefficient_loop():
    result = []
    for i in range(len(items)):
        result.append(process(items[i]))
    return result
```

→ `Claude: Refactor Code` → 獲得優化建議（列表推導式等）

### 場景 3: 快速生成測試

```python
# 選中要測試的函數
def calculate_total(items, tax_rate=0.1):
    subtotal = sum(item.price for item in items)
    return subtotal * (1 + tax_rate)
```

→ `Claude: Generate Tests` → 自動生成完整測試

### 場景 4: 向 AI 提問

選中相關代碼 → `Claude: Ask Question` → 輸入：
- "這段代碼有什麼潛在的性能問題？"
- "如何讓這段代碼更易讀？"
- "這個函數的時間複雜度是多少？"

---

## 📊 回應位置

Claude 的所有回應都會顯示在：

**底部面板 - "Claude Response"**
- 自動開啟並顯示結果
- 可滾動查看長回應
- 可複製內容

---

## ✅ 成功的標誌

### 正常運作時應該看到：

✓ 執行命令後底部面板開啟
✓ 顯示 "Claude Response" 標籤
✓ 看到 Claude 的詳細回應
✓ Console 沒有錯誤訊息

### 需要檢查的問題：

✗ "ANTHROPIC_API_KEY not set"
✗ "API Error (401)"
✗ 沒有回應或超時
✗ Console 有錯誤訊息

**遇到問題時，首先查看 Console：** `Ctrl+` `

---

## 📚 更多資源

- [完整文檔](README.md) - 詳細功能說明
- [安裝指南](INSTALLATION.md) - 詳細安裝步驟
- [更新日誌](CHANGELOG.md) - 版本歷史

---

## 🎉 開始使用！

現在你已經準備好使用 Claude AI 進行編碼了！

試試選中一段代碼，然後使用 `Claude: Explain Code` 看看 Claude 如何幫助你理解代碼。

Happy coding with Claude! 🚀
