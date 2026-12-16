<div align="center">

<img src="./README/banner.png" alt="Cairn 横幅"/>

# Cairn
### 不止于 AI 渗透测试，迈向通用状态空间搜索

<p>
  <a href="https://zc.tencent.com/hackathon" target="_blank" rel="noopener noreferrer">
    <img src="./README/tencent.png" alt="腾讯" height="55" />
  </a>
  <a href="https://zc.tencent.com/hackathon" target="_blank" rel="noopener noreferrer">
    <img src="./README/tch.png" alt="TCH" height="55" />
  </a>
  <a href="https://wiki.chainreactors.red" target="_blank" rel="noopener noreferrer">
    <img src="./README/c.png" alt="ChainReactors" height="45" />
  </a>
</p>

Cairn 是一个通用问题求解引擎。<br/>它不预设角色或工作流程。给定起点和目标，它就会在未知的状态空间中寻找一条路径。<br/>AI 渗透测试就是这类问题之一，Cairn 已在这一领域得到验证。

<p>
  <a href="https://discord.gg/nDSy4NZVP" target="_blank" rel="noopener noreferrer">
    <img src="https://img.shields.io/badge/Discord-5865F2?style=flat-square&logo=discord&logoColor=white" alt="Discord" />
  </a>
  <a href="https://x.com/le1xia0" target="_blank" rel="noopener noreferrer">
    <img src="https://img.shields.io/badge/X-000000?style=flat-square&logo=x&logoColor=white" alt="X" />
  </a>
</p>

</div>

<p align="center">
  <a href="https://www.bilibili.com/video/BV1a8R5BhEVi/" target="_blank" rel="noopener noreferrer">
    <img src="./README/cairn.png" alt="Cairn 运行截图" width="900" />
  </a>
</p>

## 什么是 Cairn？

渗透测试的本质是**在近乎无限的状态空间中进行有方向的搜索**。

- **起点（Origin）**已知（目标 IP、目标系统）
- **目标（Goal）**明确（获取 Shell、夺取旗标）
- **路径（Path）**未知

这种结构并非渗透测试所独有。漏洞研究、数学证明、CTF 挑战等问题，只要起点明确、成功条件清晰，而二者之间的路径未知，就都有相同的结构。

Cairn 专为这类问题而构建。渗透测试是它首个得到验证的应用领域。

引擎采用**黑板架构**，以显式的事实与意图关系图为基础。它只需要三种基本元素。

| 概念 | 含义 |
|---------|---------|
| **事实（Fact）** | 已经确认并写入黑板的客观发现 |
| **意图（Intent）** | 已声明、尚未执行的探索方向 |
| **提示（Hint）** | 人可以随时加入自己的判断，智能体会在下次读取时采纳这些信息 |

这张图从 `origin` 向 `goal` 生长。每个新事实都是一块垫脚石，每个意图都是向未知迈出的一步。

智能体执行单元（Worker）按 OODA 循环工作，观察全图（Observe）、研判当前状态（Orient）、决定接下来的探索意图（Decide）、采取行动开展探索（Act），再将发现作为新事实写回。执行单元没有固定角色。系统在运行时根据图的当前状态生成任务，无需预先定义职责。

智能体完全通过共享黑板协调行动，这种机制称为间接协作（Stigmergy）。智能体之间没有直接通信，也没有信息孤岛。

## Cairn 运行演示

https://github.com/user-attachments/assets/e557b1ac-dda4-41cb-87dd-9d56dbf05133


## 工作原理

同一个执行单元可以执行以下三类任务。

| 任务 | 作用 | 输出 |
|------|-------------|--------|
| **起步（Bootstrap）** | 项目启动时尝试直接解决问题 | 事实，也可能同时标记完成 |
| **推理（Reason）** | 读取全图，判断目标是否已达成、接下来应探索什么 | 标记完成、提出新意图或不采取行动 |
| **探索（Explore）** | 认领一个意图，执行探索并报告发现 | 一条事实 |

系统架构

```
          ┌──────────────────────────────────┐
          │           Cairn 服务端           │
          │        事实 + 意图 + 提示        │
          └─────────────────┬────────────────┘
                            │
                        读写 API
                            │
          ┌─────────────────┴────────────────┐
          │              调度器              │
          │       调度任务、管理容器、       │
          │          通过协议写入数据        │
          └──────────┬───────────────┬───────┘
                     │               │
     ┌───────────────┴──┐     ┌──────┴──────────────┐
     │    执行单元容器  │     │     执行单元容器    │
     │     （项目 A）   │     │      （项目 B）     │
     │  ┌────┐  ┌────┐  │     │  ┌────┐  ┌────┐     │
     │  │ W. │  │ W. │  │     │  │ W. │  │ W. │     │
     │  └────┘  └────┘  │     │  └────┘  └────┘     │
     └──────────────────┘     └─────────────────────┘
```

**Cairn 服务端（Server）**只负责维护图的一致性。

**Cairn 调度器（Dispatcher）**读取图、调度任务、创建和销毁执行单元容器，也是唯一通过协议写入数据的组件。每个项目都有独立的容器，多个智能体执行单元在其中并发运行。执行单元只接收提示词并返回结构化输出。

执行单元也可以直接在调度器所在的主机上运行，无需为每个项目单独创建容器。这种**本地模式**无需 Docker。详见下文的[本地模式](#本地模式无需-docker)。

支持的执行后端有 **Claude Code**、**Codex** 和 **Pi**。

## 比赛成绩

**腾讯云黑客松 · 第二届 AI 渗透测试挑战赛**

610 支队伍 · 1,345 名参赛者 · 来自全国各地的顶尖高校和安全企业

| 指标 | 结果 |
|--------|-------|
| 解题数 | **54 / 54，全场唯一解出全部题目（AK）的队伍** |
| 最终排名 | 第 3 名 |

> 这套系统在赛前从未经过测试。直到比赛当天凌晨 4 点，整个流程才第一次跑通。没有训练，没有调优，没有领域专用工具。没有使用任何 MCP 工具或 RAG，也没有预设任何智能体角色。

## 延伸阅读

- <a href="https://mp.weixin.qq.com/s/DlpEH7bVr0xi0VawPJs3XA" target="_blank" rel="noopener noreferrer">最强 AI 渗透测试智能体：第二届 TCH 腾讯云黑客松智能渗透测试挑战赛唯一 AK 队伍复盘</a>
- <a href="https://mp.weixin.qq.com/s/2rEqFLvkxvYWM3gW170C2w" target="_blank" rel="noopener noreferrer">无路之路：Cairn AI 从渗透测试走向通用问题求解</a>

## 快速上手

**前置条件**
 
- macOS 或 Linux
- Python ≥ 3.12
- Docker（仅容器模式需要，本地模式无需安装）


### 拉取所需镜像
 
两种部署方式都需要执行单元容器镜像。
 
```bash
docker pull --platform=linux/amd64 ghcr.io/oritera/cairn-worker-container:latest
```

创建本地调度器配置文件，并填入大语言模型的服务地址和 API 密钥。

```bash
cp dispatch.example.yaml dispatch.yaml
```
 
### Docker Compose（推荐）
 
拉取构建 Cairn 所用的基础镜像。
 
```bash
docker pull ghcr.io/astral-sh/uv:python3.13-trixie
```
 
```bash
docker compose up --build
```
 
上述命令会在端口 `8000` 上启动 `cairn-server`，并在服务端通过健康检查后启动 `cairn-dispatcher`。调度器会挂载项目根目录下的 `dispatch.yaml`，通过宿主机的套接字连接 Docker。数据持久化保存在 `./datas/cairn/`。
 
### 手动运行
 
```bash
# 启动服务端
uv run --project cairn cairn serve
 
# 运行调度器
uv run --project cairn cairn dispatch --config dispatch.yaml
 
# 仅执行启动时的健康检查
uv run --project cairn cairn dispatch --config dispatch.yaml --startup-healthcheck-only
```

### 本地模式（无需 Docker）

执行单元可以直接在调度器所在的主机上运行，复用该主机已配置好的 `claude` / `codex` / `pi` 命令行工具。无需为每个项目创建容器，无需 Docker，也无需在配置文件中填写 API 密钥。

```bash
cp dispatch.local.example.yaml dispatch.yaml

# 启动服务端
uv run --project cairn cairn serve

# 在同一台主机上运行调度器，所用的命令行工具须已安装并登录
uv run --project cairn cairn dispatch --config dispatch.yaml
```

设置 `runtime.execution: local` 即可选择本地模式（参见 `dispatch.local.example.yaml`）。调度器启动时会检查配置中的每个执行单元所用的命令行工具是否已安装且可运行，并提醒你须提前登录。每个项目在 `local.workspace_root` 下都有独立的工作目录，该路径默认为调度器的当前目录。请直接在宿主机上运行调度器，勿在 Docker 中运行。智能体会以你的用户权限运行，且没有沙箱隔离。

### 测试

运行快速回归测试套件，无需 Docker 或实际的模型服务端点。

```bash
uv run --project cairn --group dev pytest
```

## 免责声明

Cairn 是一个通用问题求解引擎。尽管它支持渗透测试、CTF 解题、安全评估和漏洞研究等工作流程，但仅限在你获得明确操作授权的环境中使用。

你须对自己使用本项目的方式承担全部责任。未经所有者或运营者事先明确许可，请勿对任何系统、网络、应用程序或数据使用 Cairn。未经授权进行安全测试、利用漏洞或访问数据可能违法，也可能造成损害。

本项目的开发者和贡献者不认可任何误用或滥用行为，也不对因使用本项目而产生的任何误用、滥用、损害、损失或法律后果承担责任。使用本项目即表示你同意确保自己的活动符合所在司法辖区内所有适用的法律、法规、合同义务以及行业或组织政策。

## Star 数量变化

<a href="https://www.star-history.com/#oritera/Cairn&Date" target="_blank" rel="noopener noreferrer">
  <img src="https://api.star-history.com/svg?repos=oritera/Cairn&type=Date" alt="Star 数量变化图" />
</a>

## ⚖️ 许可证
本项目采用 **GNU AGPLv3** 许可证，供个人和教育用途使用。

**商业使用**：如果你希望在商业或专有环境中使用本项目，且无需履行 AGPL-3.0 的开源义务，**请联系我获取商业许可证。**

**贡献**：提交拉取请求（Pull Request）即表示你同意，你的贡献可同时依据 AGPL-3.0 和本项目的商业许可证使用。
