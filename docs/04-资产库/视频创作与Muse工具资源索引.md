# 视频创作与 Muse 工具资源索引（17 项）

把项目所有者提供的三份资料全收进索引，重复只合并，不按暂时有用没用删除。2026-12-21 已核对公开仓库可访问，未安装、未运行，不登记无法回溯的历史星数。许可证列是仓库级线索；模型权重、媒体、外部提示词和肖像的权利分别核对。

## 图像与视频生成、后期（6）

- [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) ｜ GPL-3.0 ｜ 节点式工作流底座；复杂流程和本地复用时候选。
- [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) ｜ Apache-2.0（仓库 LICENSE.txt） ｜ 图生视频候选；拿同一合规首帧跑一条短镜，实际硬件和权重条款另查。
- [KlingAIResearch/LivePortrait](https://github.com/KlingAIResearch/LivePortrait) ｜ MIT（仓库代码） ｜ 用获授权的驱动素材做肖像微表情；不是 Zoe 的默认路径。
- [TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk) ｜ MIT（仓库代码） ｜ 口型同步；只在有对白需求时考虑，与本项目的 Muse 协作端是两回事。
- [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN) ｜ Apache-2.0 ｜ 人脸修复备选；仅选对照帧比较，不默认全片处理，防止改掉角色特征。
- [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) ｜ BSD-3-Clause ｜ 超分备选；不能保证恢复原本不存在的细节，先比局部和时序稳定。

## Muse 提示词与策划资源（8）

- [masonmosen/muse-video-prompt-skill](https://github.com/masonmosen/muse-video-prompt-skill) ｜ MIT ｜ 先借提示词结构；作者记录过续镜人物不一致，不能把续镜当锁脸。
- [museaigen/awesome-muse-prompts](https://github.com/museaigen/awesome-muse-prompts) ｜ MIT（仓库） ｜ 按题材查灵感；作品及预览素材的权利另核。
- [apimodels/muse-video-prompts](https://github.com/apimodels/muse-video-prompts) ｜ 仓库提供 CC BY 4.0 文本 ｜ 带原帖线索的第三方提示词索引；不据此推定每条原作和媒体都可再分发。
- [LuoJiangYong/muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill) ｜ MIT ｜ 复杂项目的前期策划、分镜和提示词；也出现在四工具清单，只列一次。下游模型可能计费。
- [Frio99/muse-ugc-skills](https://github.com/Frio99/muse-ugc-skills) ｜ MIT ｜ UGC 脚本与节奏参考；当前 Zoe 不做带货，先归档。
- [jiajinchen211320-alt/muse-hot-dance-director](https://github.com/jiajinchen211320-alt/muse-hot-dance-director) ｜ MIT ｜ 舞蹈竖屏工作流参考；和 Zoe 当前生活短片方向不符，保留但不启用。
- [tianlaiyinge/cinematic-video-master](https://github.com/tianlaiyinge/cinematic-video-master) ｜ MIT ｜ 导演、动作与光线指令的参考；作者列 Mason 仓库为底本，不当作独立工具链再装一套。
- [dichenxiang/muse-video-prompt](https://github.com/dichenxiang/muse-video-prompt) ｜ 未找到根目录 LICENSE 或 LICENSE.md ｜ 双语与多参考图提示词参考，先留链接，不复制代码或模板。

## 制作与剪辑补充（3）

- [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) ｜ Apache-2.0 ｜ 本地 HTML 到 MP4，适合片头、标题卡、字幕和动画；不代替人物生成，本地渲染免账户不代表所有云端功能免费。
- [showheyohtaki/motion-prompt](https://github.com/showheyohtaki/motion-prompt) ｜ MIT ｜ 动态示例和设计动效图库，包含运镜、转场及界面/图形等，不是 240 个纯电影运镜，也不保证自动接入 Muse。
- [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) ｜ MIT ｜ 本地转码、裁切、混音、字幕等后期选项。可查文档，未在 Muse 机器安装或实跑。

## 使用口径

Zoe 当前默认仍是一稿可用就交，必要时局部修一次。用这些资源观察微动作、光线、自然皮肤质感和裁切差异，不把作者的播放数据、夸张比例或“全部免 Key”当已验证结论。先借公开方法、自己写提示词；三方可在需要时按原链接查，不用把全集装进 Agent。
