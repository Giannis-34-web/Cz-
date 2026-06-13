# 📱 Giannis · 拾光录 — 手机端使用指南

## 目录结构

```
giannis-diary/
├── index.html              ← 桌面版（原版，File System API）
├── business-logic.md       ← 业务逻辑文档
├── spa-prompt.md           ← 原型生成提示词
│
└── pwa/                    ← 手机/PWA 版（新）
    ├── index.html          ← 移动端适配版（localStorage 存储）
    ├── manifest.json       ← PWA 清单（可安装到主屏幕）
    ├── sw.js               ← Service Worker（离线缓存）
    └── serve.py            ← 一键启动本地服务器
```

---

## 方法一：本地局域网（推荐、免费、数据在自己电脑）

### 第一步：启动服务器

```bash
cd /Users/cz/Desktop/vibe\ coding/giannis-diary/pwa
python3 serve.py
```

你会看到：

```
🌿 Giannis · 拾光录  —  本地服务器已启动

   📱 手机访问（同一 WiFi）：
      http://192.168.x.x:8765

   💻 本机访问：
      http://localhost:8765

   🛑 按 Ctrl+C 停止服务器
```

### 第二步：手机连接

1. 确保手机和电脑连着**同一个 WiFi**
2. 打开手机 Safari（iPhone）或 Chrome（Android）
3. 输入终端显示的地址（如 `http://192.168.1.100:8765`）

### 第三步：添加到主屏幕（像 App 一样用）

**iPhone (Safari)：**
1. 打开网页后，点击底部中间的「分享」按钮（📤）
2. 向下滑，选择「**添加到主屏幕**」
3. 点击右上角「添加」
4. 桌面上就会出现 🌿 拾光录 图标，点开像原生 App 一样

**Android (Chrome)：**
1. 打开网页后，点击右上角「···」
2. 选择「**添加到主屏幕**」
3. 确认添加

> ⚠️ 添加后首次打开可能需要联网加载 Tailwind CDN，之后离线也能用（Service Worker 已缓存）。

---

## 方法二：部署到公网（任何地方都能访问）

### 用 Vercel（最简单、免费）

```bash
# 安装 Vercel CLI
npm i -g vercel

# 部署 pwa 目录
cd /Users/cz/Desktop/vibe\ coding/giannis-diary/pwa
vercel --prod
```

### 用 Netlify

直接把 `pwa/` 文件夹拖到 [https://app.netlify.com/drop](https://app.netlify.com/drop)

---

## ⚠️ 手机端注意事项

| 功能 | 手机端表现 |
|------|-----------|
| **存储方式** | 自动使用 localStorage（浏览器本地存储），**不弹文件夹选择器** |
| **数据安全** | 数据在手机浏览器里，清除浏览器数据会丢失，建议定期导出 |
| **导出数据** | 设置页 → 「导出全部日记」→ 下载 JSON 文件到手机 |
| **File System API** | 手机浏览器不支持，但桌面版保留此功能 |
| **离线使用** | 添加到主屏幕后，Service Worker 会缓存页面，无网络也能打开 |
| **AI 功能** | 需要在设置中配置 API Key，手机端同样可用 |

### 数据迁移（手机 ↔ 电脑）

1. 在手机端「设置 → 导出全部日记」下载 JSON
2. 把 JSON 传到电脑
3. 电脑端打开后，可以手动查看或后续导入支持

---

## 快捷操作

- **Cmd/Ctrl + S**：保存当前笔记
- **底部导航栏**：手机端专用，五个 Tab 切换
- **顶部导航**：桌面端专用
- **周日自动提醒**：星期天打开应用弹窗提醒写周复盘

---

> 🌿 *未来可期，过去可忆*  
> 愿每次翻开拾光录，都能被温暖拥抱。
