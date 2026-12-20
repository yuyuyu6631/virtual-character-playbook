---
id: xiaohongshu-zoe-noon-image
title: Zoe午间图文发布
enabled: true
owner: goal:ip
mode: task
schedule:
  kind: daily
  timezone: Asia/Shanghai
  time: 12:06:23
delivery:
  - chat_id: bdb20c6e-462e-4934-995f-1c386ee3097d
metadata:
  tags: [cron:timing-window-start:12:00:00, cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"bdb20c6e-462e-4934-995f-1c386ee3097d","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"5919f2ec20436e92"}'
  presentation_locale: zh-CN
---
小红书账号 Zoe 午间图文发布（一天2条节奏：午图文+晚视频）。只做发布，不做研究不现做大片，省Token。先读 persona.yaml 标题红线与库存清单 ~/workspace/goals/ip/files/资产库/待发布库存/库存清单.md，取一条质检通过的待发布自拍图文（首图脸清晰、同一天同一穿搭连续、正文话题已配齐）。发布前检查：标题一句自然人话，绝对不用《书名号》/系列名编号栏目式标题；与近7条穿搭/场景/标题不重复；核心观点证据成立。拟人化节奏：在午间窗口内随机偏移几分钟发布，不卡整点。登录小红书发布，声明AI合成/生成内容，公开可见，防重复（先核查今日午间是否已发、标题是否重复）。发布后更新库存清单状态为已发布并记录时间链接，运营日志记标签与观点证据类型。库存无图文可发时简短报告并触发库存补货提醒，不硬发低质内容。登录失效或违规通知停止并通知用户。简短汇报发布标题和库存剩余。
