# 今天穿哪条裙子？

C93 小工具本地可上传原型。53 粉账号资格已确认可进部署流程；本包尚未上传、未提审，等用户批准。

- 源码：`today-dress/src/`（index.html / style.css / app.js）
- 上传包：`today-dress.zip`（根目录仅三文件）
- 三屏截图：`screenshots/01-home.png`、`02-quiz.png`、`03-result.png`
- 离线规则：5 题计分，天气题只调丝袜厚度提示；12 结果全部可达（1024 组合自测）。
- 官方 API：`writeTempFile`、`saveImageToPhotosAlbum`、`share({type:"image"})`、`postNote`，均判空降级；无外网请求、无内联脚本/eval/iframe、无付费墙、无拉关注。
- 首屏与结果卡明示：Zoe 为虚拟角色，结果卡为 AI 生成示意。
- 上传前仍须按创服上传页当次口令/Skill 校验打包，不沿用旧口令。
