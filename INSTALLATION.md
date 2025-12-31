# 安裝指南

完整的 Claude AI for Sublime Text 安裝步驟。

## 前置需求

1. **Sublime Text 4** - Build 4107 或更新版本
2. **Anthropic API Key** - 從 [console.anthropic.com](https://console.anthropic.com/) 獲取
3. **網路連接** - 需要連接到 Anthropic API

## 安裝步驟

### 步驟 1: 安裝插件

#### macOS
```bash
cd ~/Library/Application\ Support/Sublime\ Text/Packages/
git clone git@github.com:piece601/sublime-lsp-claude.git LSP-claude
```

#### Windows
```bash
cd %APPDATA%\Sublime Text\Packages\
git clone git@github.com:piece601/sublime-lsp-claude.git LSP-claude
```

#### Linux
```bash
cd ~/.config/sublime-text/Packages/
git clone git@github.com:piece601/sublime-lsp-claude.git LSP-claude
```

### 步驟 2: 獲取 API Key

1. 訪問 [console.anthropic.com](https://console.anthropic.com/)
2. 登入或創建帳號
3. 進入 **Settings** → **API Keys**
4. 點擊 **Create Key**
5. 複製 API key（以 `sk-ant-` 開頭）

⚠️ **重要：** API key 只會顯示一次，請妥善保存！

### 步驟 3: 設定 API Key

#### 選項 A: 環境變數（推薦）

**macOS/Linux (bash):**
```bash
# 添加到 ~/.bashrc
echo 'export ANTHROPIC_API_KEY="sk-ant-..."' >> ~/.bashrc
source ~/.bashrc
```

**macOS/Linux (zsh):**
```bash
# 添加到 ~/.zshrc
echo 'export ANTHROPIC_API_KEY="sk-ant-..."' >> ~/.zshrc
source ~/.zshrc
```

**Windows (PowerShell - 需要管理員權限):**
```powershell
[System.Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', 'sk-ant-...', 'User')
```

**Windows (CMD - 需要管理員權限):**
```cmd
setx ANTHROPIC_API_KEY "sk-ant-..."
```

#### 選項 B: 設定文件

1. 打開 Sublime Text
2. `Preferences` → `Package Settings` → `Claude` → `Settings`
3. 在右側面板添加：

```json
{
  "api_key": "sk-ant-..."
}
```

⚠️ **安全警告：** 此方法將 API key 以明文儲存，只在測試時使用。

### 步驟 4: 重啟 Sublime Text

設定環境變數後，**必須**完全關閉並重啟 Sublime Text。

### 步驟 5: 驗證安裝

1. 打開任何程式碼文件
2. 選中一段代碼
3. `Command Palette` (`Cmd+Shift+P`) → `Claude: Explain Code`
4. 查看底部面板的回應

✅ 如果看到 Claude 的解釋，安裝成功！

## 進階配置

### 自訂模型

`Preferences` → `Package Settings` → `Claude` → `Settings`:

```json
{
  "model": "claude-opus-4-5-20251101",  // 最強大的模型
  "max_tokens": 8192,
  "temperature": 0.7
}
```

### 可用模型

| 模型 | 特性 | 適用場景 |
|------|------|---------|
| `claude-opus-4-5-20251101` | 最強大 | 複雜任務、代碼審查 |
| `claude-sonnet-4-5-20250929` | 平衡（推薦）| 日常使用 |
| `claude-haiku-4-5-20250929` | 最快、最便宜 | 簡單任務 |

### 調整參數

```json
{
  "temperature": 0.3,  // 0.0-1.0，越低越精確
  "max_tokens": 4096   // 最大回應長度
}
```

## 故障排除

### 問題 1: "ANTHROPIC_API_KEY not set"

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
3. 如果仍失敗，使用設定文件方法

### 問題 2: "API Error (401): Invalid API key"

**可能原因：**
- API key 錯誤
- API key 已過期
- API key 有多餘空格或引號

**解決方法：**
1. 重新複製 API key
2. 確認以 `sk-ant-` 開頭
3. 在 console.anthropic.com 檢查 key 是否有效

### 問題 3: 沒有回應

**檢查步驟：**
1. 打開 Sublime Text Console (`Ctrl+` ` `)
2. 查看錯誤訊息
3. 檢查網路連接
4. 檢查 API 額度（console.anthropic.com）

### 問題 4: "Connection timeout"

**解決方法：**
- 檢查網路連接
- 檢查防火牆設定
- 檢查代理設定

## 卸載

### 完全移除插件

```bash
# macOS/Linux
rm -rf ~/Library/Application\ Support/Sublime\ Text/Packages/LSP-claude

# Windows
rmdir /s "%APPDATA%\Sublime Text\Packages\LSP-claude"
```

### 移除設定

`Preferences` → `Settings` → 刪除 Claude 相關設定

### 移除環境變數

```bash
# macOS/Linux - 從 ~/.bashrc 或 ~/.zshrc 中移除這行：
# export ANTHROPIC_API_KEY="..."

# Windows PowerShell
[System.Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', $null, 'User')
```

## 更新插件

```bash
cd ~/Library/Application\ Support/Sublime\ Text/Packages/LSP-claude
git pull
```

重啟 Sublime Text 以載入更新。

## 獲取幫助

如果遇到問題：

1. 查看 [README](README.md) 的故障排除部分
2. 檢查 [GitHub Issues](https://github.com/piece601/sublime-lsp-claude/issues)
3. 查看 Sublime Text Console 的錯誤訊息
4. 開啟新 issue 並附上：
   - Sublime Text 版本
   - 作業系統
   - 錯誤訊息
   - Console 輸出（移除 API key）

## 下一步

安裝完成後：

1. 閱讀 [README](README.md) 了解所有功能
2. 查看 [QUICK_START](QUICK_START.md) 快速上手
3. 開始使用 Claude AI 輔助編碼！

Happy coding with Claude! 🎉
