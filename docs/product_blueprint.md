# 🎾 Tennis Matrix - 产品工程蓝图 (v1.0)

## 1. 产品愿景 (Vision)
打造全网最科学、最易懂、最有趣的网球教学平台。
*   **视觉**：超越视频的“上帝视角”，利用滑动连拍技术实现对动作毫秒级的掌控。
*   **内容**：像学术论文一样严谨，像苹果官网一样精美，像漫画书一样易读。
*   **交互**：一位“东北毒舌教练”全天候陪伴，用幽默消解学习的枯燥。

## 2. 核心功能 (Core Features)

### 2.1 视觉体验：滑动连拍 (Scrubbable Sequence)
*   **交互**：用户手指左右滑动，逐帧控制动作播放/倒带。
*   **素材**：去背景/风格化的 WebP 序列帧 (12-15fps)。
*   **音效**：
    *   **静音默认**：不播放原视频背景音。
    *   **触感反馈**：在击球点 (Contact Point) 触发手机 Taptic Engine 震动。
    *   **纯净音效**：仅保留击球声 ("Pop") 和挥拍声 ("Whoosh")。

### 2.2 内容结构：渐进式披露 (The Onion Model)
*   **Level 1 (小白层)**：
    *   **可见内容**：极简核心指令 + 视觉演示 + 通俗比喻。
    *   *例*：“像举起奖杯一样。”
*   **Level 2 (原理层 - 折叠)**：
    *   **展开内容**：生物力学原理 + 常见错误 (Waiter's Tray 等)。
*   **Level 3 (硬核层 - 折叠)**：
    *   **展开内容**：流派之争 (ATP vs WTA) + 职业级细节 + 数据引用来源。

### 2.3 智能私教：网球小精灵 (Tennis Genie)
*   **形象**：悬浮在页面角落的 AI 助手。
*   **人设**：**东北毒舌教练**。专业但嘴损，幽默风趣。
*   **能力**：
    *   **语境感知**：知道用户当前在看哪个模块（如“抛球”），回答问题时优先基于当前上下文。
    *   **多模态交互**：支持文字聊天，支持点击播放东北话语音 (TTS)。
    *   **知识库**：基于 50+ 顶级教程生成的结构化数据 (RAG)。

## 3. 技术架构 (Tech Stack)

### 3.1 数据生产流水线 (The Factory)
*   **Scout**: `tennis-scout-cn` (Exa/WebSearch) -> 获取高质量 URL。
*   **Genesis**: `tennis-genesis-cn` (Gemini 1.5 Pro) -> 视频转 v1.3 Markdown。
*   **Visual**: `tool_video_to_sequence.py` (FFmpeg) -> 视频转 WebP 序列 + 关键帧提取。
*   **Knowledge**: 向量化脚本 -> Markdown 切片存入向量库/JSON索引。

### 3.2 客户端 (Client)
*   **平台**：微信小程序 (WeChat Mini Program) + iOS/Android (UniApp/Flutter)。
*   **核心组件**：`ImageSequenceView` (Canvas/Image based)。

### 3.3 后端与 AI (Backend)
*   **托管**：微信云托管 (Container) / Serverless。
*   **LLM Provider**：火山引擎 (Volcengine) - 豆包模型。
*   **TTS Provider**：火山引擎 - 东北话音色。

## 4. 成本测算 (Cost Model)
*基于 10,000 月活用户 (MAU)*

| 模块 | 策略 | 预估月费 (¥) |
| :--- | :--- | :--- |
| **流量 (CDN)** | WebP 序列 + 强缓存策略 | ¥40 - ¥80 |
| **LLM 推理** | 豆包 Pro/Lite 混合调用 | ¥160 |
| **语音转文字 (ASR)** | 使用微信小程序原生插件 | **¥0** |
| **语音合成 (TTS)** | **按需点击播放** (非自动) | ¥150 |
| **服务器** | 基础容器套餐 | ¥50 |
| **总计** | **约 ¥400 / 月** | |

## 5. 执行路线图 (Roadmap)

### Phase 1: 创世纪 (Genesis) - *Current Stage*
*   [ ] 下载种子视频 (Essential Tennis Serve)。
*   [ ] 跑通 Gemini 分析，生成第一版结构化 Markdown。
*   [ ] 跑通 FFmpeg 脚本，生成第一版 WebP 序列。

### Phase 2: 原型开发 (MVP)
*   [ ] 搭建小程序前端框架。
*   [ ] 实现滑动连拍组件。
*   [ ] 渲染 Markdown 内容。

### Phase 3: 注入灵魂 (AI)
*   [ ] 搭建 RAG 知识库。
*   [ ] 对接豆包 API，调试东北话 Prompt。

### Phase 4: 量产 (Scale)
*   [ ] 批量处理 50 个视频。
*   [ ] 上线发布。
