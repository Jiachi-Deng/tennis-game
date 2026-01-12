# 网球发球教学网站 (Tennis Serve Tutorial)

> 一个基于滚动交互的网球发球技术教学页面

**在线访问**: https://Jiachi-Deng.github.io/tennis-game/

---

## 技术栈

### 核心架构
- **纯原生 HTML5/CSS3/JavaScript** - 无框架依赖
- **CSS Sprite 动画** - 替代视频，减少 90% 带宽
- **Sticky Positioning** - 实现滚动触发的帧动画
- **CSS Custom Properties** - 主题色管理

### 关键技术实现

#### 1. CSS Sprite 动画
```javascript
// 核心逻辑：滚动位置 → 帧索引 → background-position
const frameIndex = Math.floor(progress * maxFrame);
seq.div.style.backgroundPosition = `${xPercent}% ${yPercent}%`;
```

#### 2. 滚动驱动动画
- 使用 `IntersectionObserver` 监控可见性
- `requestAnimationFrame` 平滑滚动渲染
- `position: sticky` 固定动画容器

#### 3. 性能优化
- **Sprite 合并**: 46帧/序列 → 单张图片
- **渐进式加载**: 先加载首屏，后台预加载其余
- **后备机制**: sprite 加载失败自动回退视频
- **GPU 加速**: 使用 `transform` 而非 `top/left`

### 文件结构
```
tennis-game/
├── index.html          # 主页面 (HTML + CSS + JS)
├── assets/
│   ├── sprites/        # CSS Sprite 图片 (8个序列)
│   │   ├── sprite_01.jpg
│   │   └── ...
│   └── frames/         # 原始帧素材 (开发用)
├── tools/              # 构建工具
│   ├── make_sprites.py    # 生成 sprite 图片
│   ├── pack_assets.py     # 打包资源
│   └── ...
├── docs/               # 文档
└── deploy.sh          # GitHub Pages 部署脚本
```

---

## 开发命令

### 本地开发
```bash
# 启动本地服务器
python3 serve.py 8000 192.168.x.xxx

# 访问 http://localhost:8000
```

### 部署到 GitHub Pages
```bash
# 1. 提交代码
git add .
git commit -m "update"
git push

# 2. GitHub 自动部署
# 访问 https://github.com/Jiachi-Deng/tennis-game/settings/pages
# 确保 Source = main / (root)
```

---

## 技术亮点

| 特性 | 实现方式 | 收益 |
|------|---------|------|
| 帧动画 | CSS Sprite | 视频 27MB → 图片 3MB |
| 滚动控制 | Sticky + Scroll | 无需视频播放器 |
| 响应式 | CSS Grid/Flex | 移动端自适应 |
| 离线支持 | Cache API | 可 PWA 化 |
| 无障碍 | Semantic HTML | 基础可访问性 |

---

## 依赖工具

- **FFmpeg** - 视频转帧序列
- **Python 3** - 工具脚本
- **GitHub Pages** - 免费托管

---

## License

MIT
