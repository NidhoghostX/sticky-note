# 📝 StickyNote — 桌面小便签

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15%2B-green)](https://pypi.org/project/PyQt5/)
[![License](https://img.shields.io/badge/License-GPLv3-orange.svg)](./LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)](https://www.microsoft.com/windows)

一个超轻量、可爱的 Windows 桌面便签小工具。它以悬浮球的形式常驻屏幕边缘，点击即可记录每日待办事项；未完成的任务会自动顺延到后续日期。
商用的便签工具太复杂、太难用了，不想用。

---

## ✨ 功能特性

- 🎈 **悬浮球入口**：半透明悬浮按钮常驻屏幕右侧，支持拖拽调整位置，右键可快速退出。
- 📋 **每日便签**：按日期管理任务，轻松切换不同日期查看历史记录。
- ⏳ **自动顺延**：过往未完成的任务会自动携带到当天，避免遗漏。
- ✅ **一键完成**：点击复选框即可标记完成，已完成事项以灰色显示。
- 🗑️ **删除管理**：选中任务后删除，避免误操作二次确认。
- 📅 **日期选择**：内置日历弹窗，快速跳转到任意日期。
- 💾 **本地持久化**：任务数据以 JSON 格式保存在本地，无需联网，隐私安全。
- 🎨 **可爱简洁 UI**：暖色调界面，圆角设计，适合长时间使用。

---

## 📸 界面预览

<p align="center">
  <img src="docs/assets/floating_button.png" alt="悬浮球" width="120" />
</p>
<p align="center"><em>可爱的悬浮球常驻屏幕边缘，点击或右键即可操作</em></p>

<p align="center">
  <img src="docs/assets/note_panel.png" alt="便签面板" width="360" />
</p>
<p align="center"><em>展开的便签面板：按日期管理任务，支持完成勾选与删除</em></p>

---

## 🚀 快速开始

### 环境要求

- Windows 7 及以上
- Python 3.9 或更高版本

### 1. 克隆仓库

```bash
git clone https://github.com/your-username/sticky-note.git
cd sticky-note
```

### 2. 创建虚拟环境并安装依赖

```bash
python -m venv venv
# Windows PowerShell
.\venv\Scripts\Activate.ps1
# Windows CMD
venv\Scripts\activate.bat
# Git Bash
source venv/Scripts/activate

pip install -r requirements.txt
```

### 3. 运行应用

```bash
python app/main.py
```

---

## 📦 打包成可执行文件

如果你想在没有 Python 环境的电脑上运行，可以使用 PyInstaller 打包为单个 `.exe`：

```bash
# 确保已安装依赖
source venv/Scripts/activate

# 使用 spec 文件打包
pyinstaller StickyNote.spec
```

打包完成后，可执行文件位于：

```
dist/StickyNote.exe
```

> 双击即可运行，无需额外安装 Python。

---

## 🗂️ 数据存储

StickyNote 的任务数据保存在本地 JSON 文件中：

```
%APPDATA%\StickyNote\sticky_note_data.json
```

典型路径形如：

```
C:\Users\<你的用户名>\AppData\Roaming\StickyNote\sticky_note_data.json
```

你可以随时备份或迁移该文件。

---

## 🛠️ 技术栈

- [Python 3](https://www.python.org/)
- [PyQt5](https://pypi.org/project/PyQt5/) — GUI 框架
- [PyInstaller](https://pyinstaller.org/) — 可执行文件打包

---



---

## 📄 开源协议

本项目基于 [GNU General Public License v3.0](./LICENSE) 开源。

---

## 💬 致谢

感谢每一位使用和建议 StickyNote 的朋友。如果这个小工具让你的日常更高效一点点，欢迎点亮 ⭐ Star 支持一下！
