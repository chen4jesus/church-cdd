# 恩典教会网站

一个基于 FastAPI 开发的教会网站，具有深蓝色和金色主题，丰富的动画效果。

## 功能特点

- 🏠 **首页**: 展示教会基本信息、欢迎信息和聚会时间
- ℹ️ **关于我们**: 介绍教会的使命、异象和牧师团队
- 📜 **教会历史**: 时间线展示教会的发展历程
- 🤝 **团契小组**: 展示各种团契小组，帮助会众找到归属
- 💼 **事工与活动**: 介绍教会事工和即将举办的活动
- 🎬 **主日讲道**: 展示讲道系列和具体讲道信息
- 📞 **联系我们**: 联系信息和消息表单

## 技术特点

- **后端框架**: FastAPI 0.128.0+
- **模板引擎**: Jinja2
- **数据存储**: JSON 文件 (易于编辑和更新)
- **主题设计**: 深蓝色金属质感 + 黄金色点缀
- **动画效果**: 丰富的 CSS 动画和过渡效果
- **响应式设计**: 移动端友好

## 项目结构

```
├── app/
│   ├── main.py              # 主应用和路由
│   ├── data_loader.py       # JSON 数据加载器
│   ├── templates/           # Jinja2 模板
│   │   ├── base.html       # 基础模板
│   │   ├── index.html      # 首页
│   │   ├── about.html      # 关于我们
│   │   ├── history.html    # 教会历史
│   │   ├── fellowships.html # 团契小组
│   │   ├── ministries.html  # 事工与活动
│   │   ├── sermons.html    # 主日讲道
│   │   └── contact.html    # 联系我们
│   └── static/             # 静态文件
├── data/                   # JSON 数据文件
│   ├── church_info.json   # 教会基本信息
│   ├── history.json       # 历史数据
│   ├── fellowships.json   # 团契数据
│   ├── ministries.json    # 事工数据
│   └── sermons.json       # 讲道数据
└── public/
    └── css/
        └── style.css       # 自定义样式
```

## 安装和运行

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行开发服务器

```bash
npm run dev
# 或
python -m uvicorn app.main:app --reload
```

访问 http://localhost:8000 查看网站

## 更新内容

所有数据都存储在 `data/` 目录的 JSON 文件中，可以直接编辑这些文件来更新网站内容。

### JSON 文件说明

- `church_info.json`: 教会名称、地址、联系方式、聚会时间等基本信息
- `history.json`: 教会历史时间线和重要事件
- `fellowships.json`: 团契小组信息（名称、时间、描述等）
- `ministries.json`: 事工信息和即将举办的活动
- `sermons.json`: 讲道系列和具体讲道信息

## 主题定制

主题颜色定义在 `base.html` 的 CSS 变量中：

```css
--primary-blue: #0a1628;    /* 主色调 - 深蓝色 */
--secondary-blue: #1a2744;  /* 辅助蓝色 */
--gold: #d4af37;            /* 金黄色 */
--light-gold: #f4e4bc;      /* 浅金色 */
```

## 特性

✨ 精美的深蓝色金属质感设计
🎨 丰富的动画和过渡效果
📱 完全响应式，移动端友好
📝 数据驱动，易于更新
🚀 FastAPI 高性能后端
🎭 Jinja2 模板引擎

## 许可证

© 2024 恩典教会 Grace Church. All rights reserved.
