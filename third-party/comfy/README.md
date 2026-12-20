# Wan 2.2 5B · 用自己的首帧做图生视频

[导入工作流 JSON](video_wan2_2_5B_ti2v.json) · [官方使用说明](https://docs.comfy.org/tutorials/video/wan/wan2_2)

1. 使用支持 Wan22ImageToVideoLatent 的 ComfyUI，在本地打开 JSON。先检查节点和来源。模板支持图生视频，LoadImage 已接入视频潜空间节点。
2. 按官方说明分别核对并自行准备扩散模型 wan2.2_ti2v_5B_fp16、文本编码器 umt5_xxl_fp8_e4m3fn_scaled 和 wan2.2_vae。三者均为 safetensors 文件。权重未附带，使用前分别检查许可与设备资源。
3. 在 LoadImage 选择自己有权使用的首帧，替换 example.png。把原有街头乐手的正向提示换成[角色描述](../../templates/character.md)和单个镜头动作。负向提示也要按画面风格检查。
4. 模板原始画幅为 1280 × 704，121 帧、24 帧每秒，约 5 秒。竖屏可先尝试宽 704、高 1280，预留边缘，剪辑时居中裁到 9∶16。核对首帧方向，不要拉伸。按[分镜](../../templates/storyboard.md)分段制作，剪去多余帧。
5. 原模板采样种子会随机变化。对照测试时在本地副本固定种子和参数。检查生成结果后再决定是否保留。

本项目只验证 JSON 结构和首帧连线，未实跑模型。没有附带任何示例媒体。

## 归属

- 来源为 [Comfy-Org/workflow_templates 原始 JSON](https://github.com/Comfy-Org/workflow_templates/blob/0805a5fd8701985515e2893b040d670e897ebdcd/templates/video_wan2_2_5B_ti2v.json)。
- 固定提交 `0805a5fd8701985515e2893b040d670e897ebdcd`。JSON 和[原始 MIT 许可证](LICENSE)均逐字节复制，未修改。此说明为新增文件。
- 上游[根许可证](https://github.com/Comfy-Org/workflow_templates/blob/0805a5fd8701985515e2893b040d670e897ebdcd/LICENSE)适用于仓库工作流，所选模板未发现单列许可或排除条款。许可不延伸到外部模型或用户提供的参考图。
