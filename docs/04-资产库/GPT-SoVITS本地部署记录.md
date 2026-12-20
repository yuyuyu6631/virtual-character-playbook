# GPT-SoVITS 本地部署记录（2026-12-20）

## 环境核查
- Linux VM，4 核 CPU，内存 7.8GB（检查时可用仅约 263MiB，占用很高），无 GPU
- 磁盘 149GB 可用，Python 3.12.3，git/ffmpeg 可用
- 参考音频 声线2-温暖亲切.mp3 存在，时长 10.04 秒

## 已完成
- 已读开源语音方案调研.md
- 已将官方仓库 RVC-Boss/GPT-SoVITS 浅克隆到 ~/workspace/tools/GPT-SoVITS/（约37秒）

## 阻塞（未完成）
克隆内容未通过执行风险检查：该内容在普通处理中可能运行代码。按安全规则，未运行、未安装、未导入仓库内任何代码，未下载预训练权重，未生成试听音频。需用户明确批准后才能继续安装依赖、下载权重并 CPU 推理。

## 待批准后步骤
1. 建 venv，装 CPU 版 torch 及 requirements
2. 下载官方预训练权重（GPT/SoVITS v2 等）
3. 截参考音频 3-10 秒片段+对应文本
4. 零样本推理生成台词，输出 GPT-SoVITS试听1.wav，检查时长/爆音/断句
5. 记录模型大小与推理耗时

注：本机内存当时几乎占满，即使批准，CPU 推理也可能 OOM/很慢，需在内存空闲时跑。

## 2026-12-20 续装完成（用户批准运行仓库代码后）
- venv 建于 ~/workspace/tools/GPT-SoVITS/venv（2.2GB）；CPU torch 须用 2.6.0（2.16 无 torch.jit.script，2.5.1 被 transformers 拒载 .bin），transformers 4.57.6、gradio 4.44.1、numpy 1.26.4、huggingface_hub<1、onnxruntime、resampy 等推理依赖装齐。运行须 unset no_proxy/NO_PROXY（IPv6 条目触发 httpx 报错），PYTHONPATH=.:GPT_SoVITS，is_half=False。
- 权重：整包 4.35GB 太慢，改从 HF lj1995/GPT-SoVITS 并行下 v2 必需文件共 1.2GB：chinese-hubert-base、chinese-roberta-wwm-ext-large、gsv-v2final-pretrained s1 ckpt + s2G2333k.pth（注意断点续传校验文件大小，s1/hubert 曾截断）。
- 参考音频：声线2 截 9.9 秒 32kHz 单声道 ref_zoe.wav + 对应全文 ref_text.txt。
- 推理成功：inference_cli.py 零样本，含模型加载与 g2pw 首次下载全程约 5 分 37 秒（CPU 4 线程，未 OOM；宿主可用内存低但 cgroup 内够用）。
- 产出：~/workspace/goals/ip/files/资产库/声线试听/GPT-SoVITS试听1.wav，12.46 秒、32kHz 单声道、峰值 -4.8dB 无爆音、均值 -21.5dB，有 0.9/0.66 秒自然停顿。台词为口语化版全文。
- 后续：同一命令换 target_text 即可批量生成；参考种子是合成音，TTS 腔可能遗传，正式母带建议换更自然的参考录音再克隆。

## 2026-12-20 v2：Gemini 种子 + 逐句克隆
- 用户对试听1评价：整体不如助手3条合成声线、瑕疵较大；但语气（韵律/停顿/情绪）比助手版好；清晰度/咬字不如助手版，助手版也不是很好。目标：保留 GPT-SoVITS 语气自然感，修清晰度与瑕疵。
- v1 瑕疵来源之一：inference_cli.py 写死 top_p=1、temperature=1（采样过随机）。v2 改自写脚本 synth_v2.py（在仓库根目录），逐句生成再拼接（句间静音 0.35–0.55 秒），参数 top_k=15、top_p=0.8、temperature=0.75。
- 新种子：Gemini TTS（gemini-2.5-flash-preview-tts，voice Aoede，1次调用）生成同台词口语版，15.17 秒、24kHz，停顿结构自然（0.42–0.86 秒多处）。gemini.py 已扩展 tts 子命令。产物 声线试听/Gemini试听1.wav 本身也是候选。
- 参考段：截 Gemini 种子前 8.95 秒完整句段（ref_zoe_v2.wav + ref_text_v2.txt，文本与音频按静音点对齐核对）。
- 克隆产物 声线试听/GPT-SoVITS试听2.wav：15.45 秒、32kHz，逐句时长 1.69–2.36 秒无崩坏长句，全程推理约 1 分 52 秒（模型已缓存，比 v1 快）。
- 后处理：两条均 highpass 60Hz 去直流 + loudnorm 线性归一到约 -16 LUFS（实测 Gemini -16.11、克隆 -16.28，真峰值约 -1.5dBTP，无爆音），未做降噪（底噪不明显，避免塑料感）。
- 待用户对比：Gemini 版预计清晰干净、克隆版预计语气更自然；以用户听感为准，未做听感判断。

## 2026-12-20 声音优先级与母带候选（用户放手自主优化后定）
- 用户评价v2：语气有进步但声音仍不自然；本地跑很难跑好、不如大厂商；且TTS/克隆试听甚至不如已生成视频里的原生声音。故优先级：①视频模型原生音频（提示词声音导演，段落已写入视频生成模板-一镜到底.md）②大厂商TTS备用/对比 ③本地GPT-SoVITS最后。用户不再逐条试听，有明显突破再汇报。
- Gemini TTS系统试（flash模型，导演式提示词：海边风大举手机自拍、非朗读、语速略快句尾下落、呼吸轻笑、个别字被风盖）：试听2=Kore、试听3=Achernar、试听4=Sulafat，同一台词。pro-preview-tts试Kore返回429额度限制，已停手未重试。本轮共4次调用（3成功+1个429）。
- 技术指标对比（停顿/语速/基频/能量，未做听感判断）：Kore停顿变异系数0.51最高（节奏最不均匀）、基频P10-P90跨度14.7半音最宽（情绪起伏最大）、语速3.23字/s、停顿总长3.84s最短不拖；Achernar停顿总长5.06s偏拖、RMS-22.5dB偏小；Sulafat有一处1.08s长停顿、基频中位212Hz偏高。Aoede试听1跨度仅8.6半音最平。
- 母带候选（备用级）：选Kore试听2，后处理成品 声线试听/Zoe母带候选-v1.wav（14.85s）：highpass80+lowpass8000手机麦限频、轻压缩2:1、合成粉红噪声塑形海边底噪（lowpass500+慢速起伏，约-29dB混入，无版权素材）、loudnorm约-16LUFS。配方：gemini-2.5-flash-preview-tts + voice Kore + 上述导演式提示词模板（全文见声线试听记录/模板文件声音段落改写版）。
- CosyVoice托管API价格（仅查价未购买，待用户确认）：阿里云百炼 cosyvoice-v3.5-flash 0.8元/万字符、v3.5-plus 1.5元/万字符，各有1万字符免费额度（90天）；Zoe一条台词约50字，库存量级成本可忽略，但开通需阿里云账号与付费确认。
- 还差：视频原生声的跨条声线一致性（靠提示词固定声线描述+参考视频，待库存实测）；Gemini pro档429额度恢复后可再对比；母带候选未经用户听感确认，仅备用。
