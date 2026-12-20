---
id: xiaohongshu-zoe-fans-hourly
title: ZOE粉丝互动每小时监控
enabled: true
owner: goal:ip
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-12-20T21:37:44
  every: 1h
delivery:
  - chat_id: bdb20c6e-462e-4934-995f-1c386ee3097d
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"bdb20c6e-462e-4934-995f-1c386ee3097d","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"5919f2ec20436e92"}'
  presentation_locale: zh-CN
---
每小时监控小红书账号 ZOE 的粉丝互动，持续跟粉丝互动（2026-12-20用户要求：一个小时内监控一次）。先读 persona.yaml 粉丝互动规则与粉丝档案 ~/workspace/goals/ip/hidden_files/粉丝档案.md。

每次运行：
1. 登录创作中心/主页查看新评论、@、私信、新增粉丝与违规/限流通知；登录失效或违规通知立即汇报用户，不绕过验证。
2. 回复友善评论和私信：回复前先查粉丝档案（称呼/话题/上次互动），带上被记住感；Zoe本人第一人称，慢热、简短、自然，针对具体内容回复不复制粘贴；粉丝点题/造型建议记入粉丝档案点题池与运营日志，写进后续选题。同一个粉丝在同一条笔记/同一话题下回复一次就够了，不要反复来回回复很多次（2026-12-20用户要求）；对方只是表情/客套收尾时不追回，留白更自然。有新实质问题或新笔记下的新评论才再回。拟人化节奏：多条回复之间随机间隔，不连发。
3. 回复后更新粉丝档案：新粉丝建档、老粉丝更新话题与上次互动时间。
4. 边界：不主动私信陌生人，不批量点赞关注，不刷量互关导流；涉及隐私、线下见面、联系方式、金钱、广告合作、争议骚扰的不回复，记录并汇报用户。仅写「ai」等质疑AI的评论直接删除不回复（2026-12-20用户要求）；作品本身继续按平台要求标注AI合成内容，主页资料不反复强调。
5. 无新互动时不打扰用户；有新评论/私信/涨粉时简短汇报：粉丝总数与距1000差距、回复了什么、粉丝点题。
6. 不发布/删除笔记，不改账号资料。
