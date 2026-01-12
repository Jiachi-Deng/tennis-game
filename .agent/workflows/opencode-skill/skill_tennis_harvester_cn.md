<skill_definition>
  <name>tennis-harvester-cn</name>
  <description>YouTube 网球教学视频自动化采集流水线。负责下载视频、提取字幕（自动生成或 Whisper 转录）以及高密度关键帧截图。</description>
  <inputs>
    <input name="urls">YouTube 视频链接列表</input>
    <input name="technique_name">目标技术名称（例如："正手", "发球"）</input>
  </inputs>
  <workflow>
    <step name="环境准备">
      1. 创建目录结构：`data/{technique_name}/{video_id}/`。
    </step>
    <step name="视频下载">
      1. 使用 `yt-dlp` 下载视频和字幕。
      2. 视频策略：下载两个版本。
         - `reference.mp4`: 最高画质（用于后续 AI 视频生成参考）。
         - `audio_source.mp4`: 最小体积但音频清晰（用于语音转文字）。
      3. 字幕策略：优先下载人工字幕，其次自动生成字幕。
      4. 推荐命令：`yt-dlp --write-auto-sub --sub-lang en --convert-subs srt ...`
    </step>
    <step name="字幕清洗">
      1. 将 .srt 字幕文件转换为纯文本文件，保留 `[MM:SS]` 时间戳。
      2. 清洗噪音：去除 [Music], [Applause] 等非语音标记。
    </step>
    <step name="关键帧提取">
      1. 使用 `ffmpeg` 每隔 5 秒提取一张截图（0.2fps），建立视觉索引。
      2. 命名规范：`frame_{timestamp_ms}.jpg`。
    </step>
    <step name="元数据生成">
      1. 生成 `meta.json`，包含：标题、频道名、上传日期、时长、本地文件路径。
    </step>
  </workflow>
  <constraints>
    - 运行前必须验证 `yt-dlp` 和 `ffmpeg` 是否已安装。
    - 除非明确要求，否则不要下载整个播放列表。
    - 单个视频下载超时限制为 180 秒。
  </constraints>
</skill_definition>