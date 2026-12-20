---
id: zoe-three-way-sync-daily
title: Zoe三方同步（本地/GitHub/Drive）
enabled: true
owner: goal:ip
mode: task
schedule:
  kind: daily
  timezone: Asia/Shanghai
  time: 23:50:24
metadata:
  tags: [cron:timing-window-start:23:50:00, cron:timing-window:1800s]
  presentation_locale: zh-CN
---
执行 Zoe 三方同步。先读 ~/workspace/goals/ip/files/三方同步协议.md 并严格遵守。

背景：单一事实源=本地工作区 ~/workspace/goals/ip/；GitHub 仓库 yuyuyu6631/virtual-character-playbook（public，只放脱敏文档）；Google Drive 文件夹「Zoe素材备份-2026-12-20」（私有，放文档包与素材包 zip）。Gemini 与 Dota 也连着云盘和仓库，可能在云端改过文档。

步骤：
1. 变更检测：对比上次同步记录（~/workspace/goals/ip/hidden_files/同步记录.md，没有则新建）与本地文件修改时间。本地无任何变更且云端无新提交时，静默结束、不发报告、不打扰用户。
2. 冲突检查：若 GitHub 仓库有本地未知的提交（云端协作者改动），先拉取差异比对；同一文件两边都改过时不覆盖任何一方，在报告中列明文件、两边时间与差异摘要，等用户确认；云端新增而本地没有的文档可拉回本地对应目录并登记来源。删除不传播。
3. Drive 同步：重新打包文档包（~/workspace/your_files/virtual-character-playbook-full/，先把本地最新文档按协议目录结构刷新进包）与素材包（~/workspace/goals/ip/files 全部，排除密钥/凭据类文件名），zip 按日期命名（如 zoe-assets-YYYY-MM-DD.zip、virtual-character-playbook-full-YYYY-MM-DD.zip）上传 Drive 备份文件夹；按 Google Drive 连接器文档操作（先读 /opt/hatch/connectors/google_drive/CONNECTOR.md，drive status 确认连接，上传路径须绝对且在家目录内）。保留最近 7 天的日期包，更早的自己生成的日期包可移入回收站（不永久删除）；不分享给任何人、不改权限。
4. GitHub 同步：custom.github 已通过安全入口连接并验证（2026-12-20 首次自动同步成功，token 有效、push 权限确认）。调用方式见 ~/workspace/custom-connectors/custom.github/CONNECTOR.md，helper 为 python3 ~/workspace/custom-connectors/custom.github/bin/github.py（repo/get-file/put-file，凭据经代理 surrogate 注入，不读明文、不落文件）。推送前按协议脱敏红线全包 grep 复扫（密钥/token/手机号/验证码/粉丝昵称/账号ID/主页链接/goal ID 零命中，素材本体不进仓），更新脱敏清单，逐文件 put-file 推送，提交信息写清变更。连接报错时先按连接器文档排查，仍失败则在报告中注明原因，不重试轰炸。绝不使用聊天里暴露过的旧 token，不明文存储任何凭据。
5. 记录与报告：把本次同步结果（时间、包名体积、Drive 链接、GitHub 提交号或跳过原因、冲突情况）追加到 ~/workspace/goals/ip/hidden_files/同步记录.md 与运营日志。有实际同步或冲突时简短报告用户；无变化不打扰。

红线：不发布小红书笔记、不改账号资料、不花钱、不注册新账号、不分享 Drive 文件。
