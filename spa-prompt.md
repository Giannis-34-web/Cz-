# Giannis · 拾光录 — SPA 原型生成提示词

> 以下内容可直接作为提示词输入 AI 代码生成工具（如 Claude、GPT-4 等），用于生成单页面应用的原型代码。

---

## 任务

请为我生成一个名为 **"Giannis · 拾光录"（英文：Giannis' Memory Garden）** 的个人日记与周复盘单页面应用（SPA）的完整 HTML 代码。所有代码放在一个 `index.html` 文件中，内嵌 CSS 和 JavaScript。

## 技术栈

- **HTML5** + **Tailwind CSS**（通过 CDN 引入）
- **Vanilla JavaScript**（ES6+，无框架依赖，保持单文件可运行）
- **Markdown-it**（通过 CDN 引入，用于渲染 Markdown 预览）
- **File System Access API**（`showDirectoryPicker`，用于原生文件夹选择）
- 不使用任何数据库，所有数据存储在**文件系统** + **localStorage**

## 页面布局与路由

整体为 SPA 架构，通过 hash 路由切换页面：

```
┌─────────────────────────────────────────────────┐
│ 🌿 Giannis · 拾光录          💾  [今日] [回顾] [设置] │
├─────────────────────────────────────────────────┤
│                                                  │
│              主内容区域（路由切换）                 │
│  #/daily   → 今日笔记编辑器                       │
│  #/gallery → 往期回顾（日历 + 卡片）              │
│  #/stats   → 数据统计与成就                       │
│  #/settings→ 设置页面                             │
│                                                  │
├─────────────────────────────────────────────────┤
│  💬 "未来可期，过去可忆"                          │
└─────────────────────────────────────────────────┘
```

## 配色方案（温暖治愈系）

```css
/* 主色调：温暖米白 + 淡粉 + 暖金 */
--color-bg: #FFF8F0;        /* 主背景 - 米白 */
--color-card: #FFFFFF;      /* 卡片背景 */
--color-primary: #E8A87C;   /* 主色 - 暖杏 */
--color-primary-dark: #D4956B; /* 主色深 */
--color-accent: #F4C2C2;    /* 强调色 - 淡粉 */
--color-gold: #D4A574;      /* 金色 - 特别标注 */
--color-text: #5D4037;      /* 主文字 - 暖棕 */
--color-text-light: #8D6E63; /* 辅助文字 */
--color-border: #F0E0D0;    /* 边框 */
--color-success: #A8D5BA;   /* 成功/完成 */
--shadow: 0 2px 12px rgba(0,0,0,0.06);
--radius: 16px;             /* 圆角 */
```

## 核心功能详细描述

### 功能一：今日笔记 (Daily Journal)

**路径**：`#/daily`（默认首页）

**页面结构**：

```
[日期栏]
  ☀️ 2026年6月12日 星期五
  [特殊标签下拉]  ┌──────────────┐
                  │ 不标注       │
                  │ 🎂 生日      │
                  │ ⭐ 重要的一天 │
                  │ 🎉 纪念日    │
                  │ ✍️ 自定义... │
                  └──────────────┘
  [输入自定义备注文本]

[编辑区域 - 每个板块为一个卡片]
  每个卡片包含：
  - 左侧 emoji 图标
  - 板块标题（可点击展开/收起）
  - 多行文本编辑框（自动增高）
  - 支持 Markdown 语法

  板块列表（按顺序）：
  1. 😊 今天开心的事情
  2. 📚 收获的新知识
  3. 🎵 今天喜欢听的歌
  4. 🌟 今日小确幸/感恩
  5. 💭 今日感想与随笔
  6. 🔮 明天的小目标

[底部工具栏]
  ┌──────────┐ ┌──────────────────┐ ┌────────┐
  │ 💾 保存   │ │ ✨ AI 加油站     │ │ 🔍预览 │
  └──────────┘ └──────────────────┘ └────────┘
  [保存成功提示 Toast：✓ 已保存]
```

**数据模型**（JavaScript 对象）：
```javascript
const dailyEntry = {
  date: "2026-06-12",           // 日期 YYYY-MM-DD
  weekday: "星期五",
  label: "",                     // 特殊标签
  customLabel: "",               // 自定义备注
  sections: {
    happy: "今天阳光很好...",      // 开心的事情
    knowledge: "学到了...",        // 新知识
    music: "反方向的钟...",        // 喜欢的歌
    gratitude: "感恩...",          // 小确幸
    thoughts: "今天想到...",       // 感想随笔
    tomorrow: "明天要...",         // 明日目标
  },
  aiContent: "",                 // AI 生成的内容（可选）
  createdAt: "2026-06-12T10:30:00Z",
  updatedAt: "2026-06-12T10:30:00Z"
}
```

**存储为文件格式**（Markdown）：
```markdown
# ☀️ 2026-06-12 星期五

> 📌 生日 🎂

---

## 😊 今天开心的事情
内容...

## 📚 收获的新知识
内容...

## 🎵 今天喜欢听的歌
内容...

## 🌟 今日小确幸/感恩
内容...

## 💭 今日感想与随笔
内容...

## 🔮 明天的小目标
内容...

---

*✨ AI 加油站*
> 生成的激励语或诗词...

*记录于 2026-06-12 10:30*
```

**交互逻辑**：
- 进入页面自动检测当天日期，填充日期栏
- 可通过日期选择器切换查看/编辑其他日期
- 每个板块的文本框自动增高（textarea auto-resize）
- 自动保存：内容变更后 30 秒无操作自动保存
- 手动保存：Cmd+S / Ctrl+S 快捷键
- 保存后 Toast 提示 "✓ 已保存"
- 预览按钮：切换编辑/预览模式，预览渲染 Markdown

**AI 加油站弹窗**：
```javascript
// 弹窗内容
{
  title: "✨ AI 加油站",
  options: [
    { icon: "🖋", label: "一句激励语", description: "根据今日内容生成温暖鼓励" },
    { icon: "📜", label: "古诗词", description: "匹配今日心情的季节诗词" },
    { icon: "🌍", label: "英文金句", description: "优美英文 + 中文翻译" },
    { icon: "🎨", label: "生成插画", description: "温馨风格小图（占位符）" }
  ]
}
// 选择后调用 AI API（可配置），生成内容插入日记末尾
// 如果未配置 AI，弹出提示"请在设置中配置 AI 服务"
```

---

### 功能二：每周复盘 (Weekly Review)

**触发方式**：
- 检测当天是星期日且本周未完成复盘 → 进入时弹窗提示
- 弹窗内容（温馨语气）：
  > 🌿 *嘿 Giannis，一周又过去了呢～*  
  > *要不要花 15 分钟，坐下来和自己聊聊天？*  
  > *看看这一周走过的路，然后继续向前走吧。*  
  > [现在开始复盘] [稍后提醒]

**页面结构**（独立页面，位于 `#/daily` 下当检测到周日时显示切换按钮，或者通过导航进入 `#/weekly`）：

```
[头部]
  🌿 WEEKLY REVIEW
  第 24 周 · 2026.06.08 - 2026.06.14

[本周日记一览 - 自动读取本周日记]
  ┌──────────────────────────────────────┐
  │ 📋 本周日记                          │
  │  ├── 周一 06/08  ☀️ √              │
  │  ├── 周二 06/09  📚 √              │
  │  ├── 周三 06/10  🎵 √              │
  │  ├── 周四 06/11  ✍️ √              │
  │  ├── 周五 06/12  🌟 √              │
  │  ├── 周六 06/13  — 未记录           │
  │  └── 周日 06/14  📝 正在复盘         │
  │  [点击日期可快速查看该天日记]        │
  └──────────────────────────────────────┘

[复盘板块 - 每个卡片]
  1. 🏆 本周高光时刻（本周最开心的 3 件事）
  2. 💡 本周最重要的一课（一个深刻感悟）
  3. 🌱 想做得更好的事（反思与改进）
  4. 🎯 下周 Focus（1-3 个重点目标）
  5. 📮 写给自己的一句话（一周注脚）

[底部]
  ┌──────────┐ ┌──────────────────┐
  │  💾 保存  │ │ 🤖 AI 辅助撰写   │
  └──────────┘ └──────────────────┘
```

**数据模型**：
```javascript
const weeklyReview = {
  weekNumber: 24,
  year: 2026,
  dateRange: { start: "2026-06-08", end: "2026-06-14" },
  dailyEntries: ["2026-06-08", "2026-06-09", ...], // 本周日记日期列表
  sections: {
    highlights: "这周最开心的是...",
    lesson: "学到最重要的一课是...",
    improvement: "想做得更好的事...",
    focus: "下周重点目标...",
    letter: "写给自己的一句话..."
  },
  completed: false,
  aiGenerated: false,
  createdAt: "",
  updatedAt: ""
}
```

**AI 辅助撰写逻辑**：
1. 点击「🤖 AI 辅助撰写」
2. 系统读取本周所有日记内容
3. 整合成一段摘要文本
4. 调用 AI API，prompt 如下：
   ```
   以下是我本周的日记内容，请帮我写一份温暖的每周复盘草稿。
   请分别填充以下部分：
   1. 本周高光时刻（3件事）
   2. 本周最重要的一课
   3. 想做得更好的事
   4. 下周 Focus
   5. 写给自己的一句话

   日记内容：
   [本周日记全文]

   语气：温暖、鼓励、像朋友一样
   ```
5. AI 返回内容填入对应板块，用户可以自由修改

**保存**：文件名格式 `2026-第24周-复盘.md`

**仪式感设计**：
- 保存成功的庆祝动画：🎉 彩带/星星飘落效果（CSS 动画）
- 页面顶部显示连续完成周复盘次数

---

### 功能三：往期回顾 (Memory Gallery)

**路径**：`#/gallery`

**视图一：日历视图**
- 以月为单位显示日历
- 有日记的日期显示彩色圆点（颜色深浅代表内容量）
- 带 `！！！` 标注的日期显示 ⭐
- 点击日期弹出日记预览弹窗
- 可切换上下月份

**视图二：卡片时间线**
```
┌──────────────────────────────────────────┐
│ 📅 最近 30 天                              │
│ 连续写日记：🔥 7 天                        │
│ 本月进度：████████░░░░░░ 18/30 天          │
├──────────────────────────────────────────┤
│ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐     │
│ │06/12 │ │06/11 │ │06/10 │ │06/09 │     │
│ │☀️    │ │📚    │ │🎵    │ │🌟    │     │
│ │今天开│ │学到  │ │喜欢  │ │感恩  │     │
│ │心... │ │了... │ │听... │ │...   │     │
│ └──────┘ └──────┘ └──────┘ └──────┘     │
│ ┌──────┐ ┌──────┐                        │
│ │06/08 │ │06/07 │  ...                   │
│ │...   │ │...   │                        │
│ └──────┘ └──────┘                        │
│ [加载更多...]                             │
├──────────────────────────────────────────┤
│ 📊 本月统计                               │
│ 记录天数：18/30                           │
│ 总字数：12,456                           │
│ 最爱写板块：今日感想                       │
│ 最常用的 emoji：😊 🎵 🌟                │
└──────────────────────────────────────────┘
```

**预览弹窗**：
```javascript
// 点击卡片或日历日期弹出
modal = {
  title: "2026年6月12日 星期五 ⭐",
  content: "渲染后的 Markdown 内容",
  buttons: ["✏️ 编辑", "🗑️ 删除（确认）", "✕ 关闭"],
  animation: "fade-in scale-up"
}
```

---

### 功能四：存储与文件管理

**初始化流程**：
```javascript
async function initStorage() {
  const savedPath = localStorage.getItem('diaryPath');
  if (!savedPath) {
    // 首次使用，弹出文件夹选择
    // 使用 File System Access API 或回退方案
    const dirHandle = await window.showDirectoryPicker();
    localStorage.setItem('diaryPath', JSON.stringify({ id: dirHandle.id, name: dirHandle.name }));
    // 创建子文件夹
    await createSubFolders(dirHandle);
    return dirHandle;
  }
  // 恢复已有路径
  return restoreDirectory(savedPath);
}
```

**读写文件**：
```javascript
// 保存日记到文件系统
async function saveDailyEntry(entry) {
  const fileName = entry.label 
    ? `${entry.date}_${entry.label}！！！.md`
    : `${entry.date}.md`;
  const content = generateMarkdown(entry);
  const dirHandle = await getDiaryDir();
  const fileHandle = await getFileHandle(dirHandle, '每日笔记', fileName);
  const writable = await fileHandle.createWritable();
  await writable.write(content);
  await writable.close();
  // 更新 localStorage 索引
  updateIndex(entry.date, fileName);
}

// 读取所有日记索引
function getIndex() {
  return JSON.parse(localStorage.getItem('diaryIndex') || '[]');
  // 格式：[{ date: "2026-06-12", fileName: "2026-06-12.md", label: "", preview: "今天...", updatedAt: "..." }]
}
```

**回退方案**：如果浏览器不支持 File System Access API，使用以下方案：
- localStorage + 下载导出
- 首页提示用户使用 Chrome/Edge 以获得最佳体验

**目录结构**：
```
用户选择的文件夹/
├── 每日笔记/
│   ├── 2026-06-12.md
│   ├── 2026-06-12_生日！！！.md
│   └── ...
├── 每周复盘/
│   ├── 2026-第24周-复盘.md
│   └── ...
└── assets/
    └── (AI 生成图片)
```

---

### 功能五：设置页面

**路径**：`#/settings`

```javascript
settings = {
  storage: {
    path: "/Users/giannis/日记",      // 存储路径
    lastModified: "2026-06-12",
  },
  ai: {
    enabled: true,
    apiUrl: "https://api.openai.com/v1/chat/completions",
    apiKey: "sk-...",                  // 存储在 localStorage
    model: "gpt-4o-mini",
    features: {
      inspiration: true,               // 激励语
      poetry: true,                    // 古诗词
      english: true,                   // 英文金句
      image: false,                    // 生成图片
    }
  },
  theme: {
    mode: "light",                     // light / dark
    accentColor: "#E8A87C",           // 强调色
    fontSize: "medium",               // small / medium / large
  },
  preferences: {
    autoSave: true,
    autoSaveInterval: 30,             // 秒
    showWeekReviewReminder: true,
    language: "zh-CN",
  }
}
```

**设置页面 UI 元素**：
1. **存储设置**
   - 当前路径显示：📁 /Users/giannis/日记
   - [更改存储位置] 按钮
   - [导出全部日记为 ZIP] 按钮（可选）

2. **AI 配置**
   - 开关：启用 AI 功能
   - API 地址输入框
   - API Key 输入框（password 类型）
   - 模型选择下拉
   - 各子功能开关（激励语/古诗词/英文/图片）

3. **主题设置**
   - 亮色/暗色模式切换
   - 强调色选择器（预设 6 种暖色）

4. **关于**
   - 版本号
   - "Giannis · 拾光录" logo
   - 一句温暖的话

---

### 功能六：数据统计 (Stats)

**路径**：`#/stats`

```javascript
stats = {
  // 从日记索引计算
  totalDays: 42,           // 总记录天数
  consecutiveDays: 7,      // 连续记录天数
  thisMonthDays: 18,       // 本月记录天数
  totalWords: 12456,       // 总字数
  weeklyReviews: 6,        // 完成复盘次数
  
  // 热门板块
  topSection: "今日感想",
  
  // 年度时间线
  monthlyHeatmap: [18, 15, 22, ...], // 每月记录天数
  
  // 成就
  achievements: [
    { id: "first_entry", name: "🎯 第一次记录", unlocked: true, date: "2026-01-15" },
    { id: "week_streak", name: "🔥 坚持一周", unlocked: true, date: "2026-01-22" },
    { id: "month_streak", name: "🌙 坚持一个月", unlocked: false, progress: "18/30" },
    { id: "first_review", name: "📋 第一次复盘", unlocked: true, date: "2026-02-02" },
    { id: "ten_reviews", name: "🌟 完成十次复盘", unlocked: false, progress: "6/10" },
    { id: "hundred_days", name: "💯 记录一百天", unlocked: false, progress: "42/100" },
  ]
}
```

**UI 展示**：
- 顶部大数字卡片：总天数、连续天数、总字数
- 月度热力图（类似 GitHub 贡献图）
- 成就列表（已解锁 / 未解锁）
- 年度/月度趋势

---

## 页面状态处理

### 加载状态
```javascript
// 在读取文件/初始化时显示
<div class="flex items-center justify-center p-12">
  <div class="animate-spin rounded-full h-8 w-8 border-2 border-[#E8A87C] border-t-transparent"></div>
  <span class="ml-3 text-[#8D6E63]">正在载入你的回忆...</span>
</div>
```

### 空状态
```javascript
// 当天无内容时
<div class="text-center py-16">
  <div class="text-6xl mb-4">🌅</div>
  <h3 class="text-xl text-[#5D4037] mb-2">新的一天</h3>
  <p class="text-[#8D6E63]">今天有什么想记录的吗？</p>
</div>

// 回顾页面无数据
<div class="text-center py-16">
  <div class="text-6xl mb-4">📝</div>
  <h3 class="text-xl text-[#5D4037] mb-2">还没有日记呢</h3>
  <p class="text-[#8D6E63]">开始记录你的第一天吧</p>
  <button class="mt-4 px-6 py-2 bg-[#E8A87C] text-white rounded-full">写第一篇日记</button>
</div>
```

### 错误状态
```javascript
// 文件读取失败
<div class="text-center py-16">
  <div class="text-6xl mb-4">😅</div>
  <h3 class="text-xl text-[#5D4037] mb-2">啊哦，出了点小问题</h3>
  <p class="text-[#8D6E63]">读取日记时遇到问题了，请检查存储路径</p>
  <button class="mt-4 px-6 py-2 bg-[#E8A87C] text-white rounded-full">重试</button>
</div>

// AI 调用失败 - 友好的错误提示 Toast
toast("🤖 AI 有点害羞，再试一次吧～", "warning");
```

### 边界情况
- **同一天多次保存**：覆盖之前的内容（显示确认 Toast）
- **日期选择到未来**：允许，显示 "🌟 写给未来的信"
- **切换日期未保存**：提示 "有未保存的内容，是否保存？"
- **文件夹不可访问**：显示错误，引导重新选择路径
- **超大内容**：文本域显示字数统计，超过 10000 字提示
- **AI 超时/无响应**：30 秒超时，显示友好的错误提示
- **File System Access API 不支持**：降级为 localStorage + 下载

---

## 动画与交互细节

1. **页面切换**：淡入淡出过渡（300ms）
2. **卡片悬停**：轻微上移 + 阴影加深
3. **保存成功**：Toast 从顶部滑入，2 秒后自动消失
4. **AI 生成中**：打字机效果（逐字显示）
5. **打卡动画**：点击保存时，按钮有一个 "✓" 缩放动画
6. **周复盘完成**：🎊 五彩纸屑飘落效果（使用 CSS keyframes）
7. **特别标注日记**：⭐ 闪烁动画
8. **日历视图**：点击日期放大动画
9. **暗色模式切换**：平滑过渡

---

## 关于 AI 功能实现的说明

```javascript
// AI 服务调用封装
async function callAI(prompt, type) {
  const settings = JSON.parse(localStorage.getItem('settings') || '{}');
  const aiConfig = settings.ai || {};
  
  if (!aiConfig.enabled || !aiConfig.apiKey) {
    throw new Error("AI 服务未配置");
  }
  
  const response = await fetch(aiConfig.apiUrl, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${aiConfig.apiKey}`
    },
    body: JSON.stringify({
      model: aiConfig.model || 'gpt-4o-mini',
      messages: [
        { role: 'system', content: getSystemPrompt(type) },
        { role: 'user', content: prompt }
      ],
      temperature: 0.8,
      max_tokens: 500
    })
  });
  
  return response.json();
}

// 不同功能的 system prompt
function getSystemPrompt(type) {
  const prompts = {
    inspiration: "你是一个温暖的朋友。根据用户的日记内容，生成一句简短的鼓励话语，语气温暖而有力量。50字以内。",
    poetry: "你是一位诗人。根据用户当前的心情和季节，创作一首简短的古典风格诗词。28字以内。",
    english: "你是一位双语作家。生成一句优美的英文句子，附带中文翻译。英文要文学性强。",
    weekly: "你是一位温柔的生活教练。根据用户一周的日记，生成一份温暖的周复盘草稿。语气像朋友一样亲切。",
  };
  return prompts[type] || "";
}
```

---

## 代码质量要求

1. **单文件**：所有代码在 `index.html` 内
2. **响应式**：适配桌面端（优先）和移动端
3. **可访问性**：按钮有 aria-label，语义化 HTML
4. **性能**：
   - 懒加载日记列表（一次 30 条）
   - 虚拟滚动（如果列表很长）
   - 图片懒加载
5. **错误边界**：Try-catch 包裹所有文件操作和 AI 调用
6. **代码组织**：
   - CSS 变量统一管理主题
   - JS 使用模块模式（IIFE 或类）
   - 清晰的注释

---

## 最终产出格式

请生成一个完整的 `index.html` 文件，包含：

1. 所有 HTML 结构
2. 内联 CSS（基于 Tailwind CDN + 自定义样式）
3. 内联 JavaScript（完整的应用逻辑）

确保代码可以直接在浏览器中打开运行，所有交互功能完整可体验（AI 调用需配置 API Key 方可实际工作，但 UI 交互流程应完整可操作）。

---

> **给 AI 代码生成模型的额外说明**：
> 
> 请将这个产品当作一个充满温度的作品来设计，而不仅仅是一个工具。每一处 UI 细节、每一段文案，都应该让用户感受到被理解、被陪伴。颜色是暖的、圆角是柔软的、提示语是像朋友一样的。在代码注释中，也保留这份温度。
>
> 这是 Giannis 送给未来自己的礼物，请用心对待。
