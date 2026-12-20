# 开源 Agent 自代理小红书：资源与 Super Idea（2026-12-20 调研）

## 一、平台操作层（手）
- xpzouying/xiaohongshu-mcp：最主流，Go+浏览器自动化，13个MCP工具（登录/搜索/发布图文视频/互动），约1.7万星。风险：cookie自动化、平台查AI托管，封号风险自担；我们已有浏览器链路，暂不替换，只借鉴工具划分与风控节奏。
- autoclaw-cc/xiaohongshu-mcp-skills：8个SKILL.md把13个工具编排成操作规程，只读直接执行、写操作需确认。借鉴：规程分层与风险分级。
- DeliciousBuding/xiaohongshu-skill：Python Playwright，JSON输出，模板/策略/SOP，审批门控。借鉴：approval-gated 与策略文件设计。
- white0dew/XiaohongshuSkills：CDP命令行，含创作者中心数据导出。借鉴：数据回收自动化。
- sykuang/rednote-mcp：Node/TS Playwright 版，面向海外 rednote.com，npx直装。借鉴：TS实现与Hermes插件形态。

## 二、运营大脑层（脑）
- Xiangyu-CAS/xiaohongshu-ops-skill：推荐流分析、账号诊断、选题、爆款拆解、复盘，知识库沉淀。最贴合我们周复盘，借鉴其工作流路由与蓝海判定。
- 554022647henry-boop/xhs-ai-workflow：全Markdown驱动，人只负责决策和核心观点，AI做调研起草配图发布。印证核心观点定稿的重要性，借鉴主控Prompt+agents分工文件结构。
- ZJU-REAL/Easel：五层工作流（发现→策划→创作→发布→归因），账号画像持续进化，十平台发布。借鉴：归因回写账号画像的闭环。
- comeonzhj/Auto-Redbook-Skills：标题正文封面卡片一条龙，Markdown渲染卡片。借鉴：图文卡片渲染管线（我们是真人自拍图文，不用卡片风，只借排版自动化）。
- Panniantong/Agent-Reach：跨平台搜索读取（小红书/X/YouTube/B站），选题雷达。借鉴：对标与热点采集层。
- zhangxun-ai/hongyan-mcp：小红书+抖音研究MCP，转写评论、digest.md+gaps报告。借鉴：研究产物结构（高信号摘要+缺口清单）。

## 三、虚拟人设层（魂）
- zirelia/zirelia：自主虚拟网红引擎，YAML定义人设、ChromaDB记忆防重复、一致脸生成、拟人化随机发布时间。借鉴：人设YAML化、发布时刻随机化、记忆去重。
- Yuralume/yuralume-core：角色有自己的日程、五层记忆（身份/生活/情感/互动/信任）、梦境巩固、主动发帖信号。借鉴：给Zoe建生活日程与情绪残留，让内容从她的日子里长出来。
- parallelarc/Awesome-AI-Waifu：人格Agent资源大全（记忆身份/具身/运行时）。

## 四、落到 Zoe 的 Super Idea（按价值排序）
1. 人设即代码：把Zoe写成一份 persona.yaml（核心观点、特征生长曲线、生活日程、符号物、语言习惯、红线），所有定时任务/Pi Agent/生成提示词都从它派生，改人设只改一处。
2. 生活日程驱动选题：先排她的一天/一周（上班、买菜、海边、宅家），内容从日程事件里选，不再凭空想选题；情绪残留影响下一条语气。
3. 记忆去重与连续性检查：发布前查历史库（穿搭/场景/台词/动作是否重复、生活连续性是否断裂），像Zirelia的ChromaDB防重复，我们用资产库清单+向量检索实现。
4. 归因回写画像：每条数据回收后自动更新账号画像（哪种穿搭/场景/观点证据有效），下周选题权重随之调整，Easel式闭环。
5. 风险分级规程：只读操作自动跑，写操作（发布/回复/删除）按规则分级，我们已全自动但保留违规监测与立即汇报。
6. 拟人化节奏：发布时间在高峰窗口内随机偏移、回复间隔随机，避免机器节律被识别。
7. 特征生长档案：每月固定机位对比照+特征变化记录（妆容/发型/气质/生活半径），做成可视化成长线，本身就是内容素材。
8. 粉丝记忆：记住每个互动粉丝的称呼与话题，下次回复带上，制造被记住感；同一粉丝一话题只回一次的规则不变。
