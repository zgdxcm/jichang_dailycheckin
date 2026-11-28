# iKuuu 每日自动签到

🚀 基于 GitHub Actions 实现 iKuuu 每日自动签到，支持多账号签到及 Telegram Bot 消息推送，无需服务器，无需保持设备在线。

本脚本仅适用于 iKuuu 机场。如果需要其他基于 SSPANEL 的机场签到脚本，请移步 [通用机场签到项目](https://github.com/bighammer-link/jichang_checkin)。

## ✨ 功能介绍

- 每日自动签到，领取免费流量。
- 支持多个账号同时签到。
- 支持 Telegram Bot 消息推送。
- 自动统计签到成功及失败数量。
- 支持北京时间显示。
- 支持 GitHub Actions 定时执行和手动执行。

## 📬 Telegram 消息推送

本项目使用 Telegram Bot API 进行消息推送。

### 获取 Bot Token

1. 打开 Telegram，搜索 [@BotFather](https://t.me/BotFather)。
2. 发送 `/newbot` 创建机器人。
3. 根据提示设置机器人名称和用户名。
4. 获取 Bot Token。

### 获取 Chat ID

1. 打开自己创建的机器人，发送 `/start`。
2. 在浏览器中访问：

   `https://api.telegram.org/bot你的TOKEN/getUpdates`

3. 找到返回数据中的 `chat.id`，复制对应数字。

如果不需要 Telegram 消息推送，可以不配置 `TG_BOT_TOKEN` 和 `TG_CHAT_ID`。

## 🛠️ 部署过程

### 1. Fork 仓库

点击本仓库右上角的 `Fork`，将项目复制到自己的 GitHub 账号下。

### 2. 配置环境变量

进入仓库的：

`Settings → Secrets and variables → Actions`

新建以下参数：

| 参数 | 内容 | 变量类型 |
|---|---|---|
| EMAIL | iKuuu 登录邮箱 | Secrets |
| PASSWD | iKuuu 登录密码 | Secrets |
| TG_BOT_TOKEN | Telegram 机器人 Token | Secrets |
| TG_CHAT_ID | Telegram 聊天 ID | Secrets |

### 3. 多账号配置

如果需要同时签到多个账号，请使用英文逗号分隔，邮箱与密码必须一一对应。

EMAIL 示例：

`user1@example.com,user2@example.com`

PASSWD 示例：

`password1,password2`

单账号直接填写邮箱和密码即可。

### 4. 启用 GitHub Actions

进入仓库顶部的 `Actions` 页面，启用工作流。

选择对应的签到任务，点击 `Run workflow` 手动运行一次。

运行成功后，GitHub Actions 将根据工作流中的定时配置自动执行每日签到。

### 5. 查看签到结果

进入 `Actions` 页面查看运行日志，同时 Telegram Bot 将发送签到结果。

## 📱 Telegram 推送示例

🚀 iKuuu 自动签到

━━━━━━━━━━━━━━

📅 时间：2026-11-28 09:00:00

👤 账号数量：2

✅ 成功：2

❌ 未成功：0

━━━━━━━━━━━━━━

✅ 账号 1

user1@example.com

签到成功，获得 512 MB 流量

✅ 账号 2

user2@example.com

签到成功，获得 368 MB 流量

━━━━━━━━━━━━━━

🤖 GitHub Actions 自动执行

以上流量仅为展示示例，实际签到结果以网站返回信息为准。

## ⚠️ 注意事项

- 请勿公开账号密码和 Telegram Bot Token。
- 请确保多个邮箱与密码的数量及顺序一致。
- iKuuu 可能不定期更换域名，如签到失败，请检查脚本中的网站地址。
- GitHub Actions 定时任务可能存在延迟。
- Fork 仓库后，请注意上游更新，避免覆盖自己修改的 Telegram 推送代码。

## 📢 免责声明

本项目仅供个人学习和交流使用，请遵守相关平台的服务条款。
