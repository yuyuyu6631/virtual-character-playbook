---
id: pi-glm-quota-check
title: Pi GLM 额度恢复检查
enabled: true
owner: goal:ip
mode: task
schedule:
  kind: runonce
  timezone: Asia/Shanghai
  at: 2026-12-21T10:12:10
delivery:
  - chat_id: bdb20c6e-462e-4934-995f-1c386ee3097d
metadata:
  tags: [cron:timing-window-start:10:00:00, cron:timing-window:7200s]
  originating_chat_context_json: '{"chat_id":"bdb20c6e-462e-4934-995f-1c386ee3097d","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"5919f2ec20436e92"}'
  presentation_locale: zh-CN
---
检查真 Pi 框架的智谱 GLM Agent 周额度是否恢复（用户2026-12-20说后期检查一下就行）。

背景：Pi Coding Agent 1.10.0 装在 ~/workspace/tools/pi-agent/，启动命令 ~/workspace/custom-connectors/custom.zhipu-glm/bin/pi_glm.sh，默认模型 glm-5.3-flash，key 走保险库代理值不落明文。2026-12-20晚实测返回429代码1113，用户确认是周额度用完。先读 ~/workspace/custom-connectors/custom.zhipu-glm/CONNECTOR.md。

只做一次最小真调用验证：运行 pi_glm.sh -p "只回复两个字：在的"，不要改任何文件、不要做其他任务。
- 若成功回复：说明代理值替换全程通、Pi Agent 可正式分流干活。更新 CONNECTOR.md 的额度状态为已恢复并记录日期，向用户简短汇报通了。
- 若仍是429/1113额度不足：不要重试、不要换模型试探。创建一个新的 runonce 检查任务（id 用 pi-glm-quota-check-next-日期，owner goal:ip）安排到次日上午窗口，内容同本任务；若已到2026-12-27仍未恢复，不再续排，向用户汇报仍未恢复。未恢复时不要打扰用户，只续排即可。
- 若是其他错误（如代理值不被接受、Pi 把key写日志/落盘）：立即停下，不要改用明文key，向用户汇报具体错误。
