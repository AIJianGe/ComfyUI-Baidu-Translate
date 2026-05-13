# ComfyUI-Baidu-Translate

一个基于百度翻译 API 的 ComfyUI 节点，支持自动缓存 Access Token，无需手动获取。

## 功能特点

- 支持多语言互译
- 自动获取并缓存 Access Token（有效期29天）
- 简单易用，只需填入 API Key 和 Secret Key
- 错误时自动抛出异常，工作流停止

## 安装方法

1. 将此仓库克隆或下载到 ComfyUI 的 `custom_nodes` 目录
2. 重启 ComfyUI

## 使用教程

### 1. 创建百度账号

访问 [百度智能云](https://cloud.baidu.com/) 注册并登录账号。

### 2. 创建应用并获取 API Key

1. 访问 [百度 AI 开放平台 - 应用列表](https://console.bce.baidu.com/ai/#/ai/ocr/app/list)
2. 点击"创建应用"
3. 填写应用名称（如：ComfyUI-Translate）
4. 选择应用类型（个人或企业）
5. 点击"立即创建"

### 3. 开通翻译服务

1. 访问 [通用翻译 - 百度 AI 开放平台](https://cloud.baidu.com/doc/MT/s/4kqryjku9)
2. 点击"立即使用"或"开通服务"
3. 在应用列表中找到刚创建的应用，复制：
   - **API Key**（填入节点的 API Key 框）
   - **Secret Key**（填入节点的 Secret Key 框）

### 4. 在 ComfyUI 中使用

1. 在 ComfyUI 节点菜单中找到 `AI剑歌/BaiduTranslate/Baidu Translate`
2. 将 API Key 和 Secret Key 填入对应输入框
3. 输入要翻译的文本
4. 选择源语言和目标语言
5. 执行工作流

## 节点说明

### 输入参数

- `from_translate`：源语言（默认自动检测）
- `to_translate`：目标语言（默认英语）
- `api_key`：百度 API Key
- `secret_key`：百度 Secret Key
- `text`：要翻译的文本

### 输出参数

- `text`：翻译后的文本

## 案例工作流

在 `simple_workflow` 目录下提供了示例工作流 `jiange百度翻译.json`，可以直接导入使用。

![节点使用示例](simple_workflow/jobpic.png)

## 注意事项

- Access Token 会自动缓存到本地文件 `baidu_token_cache.json`，29天内无需重新获取
- 缓存文件已在 `.gitignore` 中，不会被提交到仓库
- 如有问题请检查 API Key 和 Secret Key 是否正确，以及翻译服务是否已开通

## 许可证

MIT License
