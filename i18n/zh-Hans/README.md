[English](../../README.md) · [Português (Brasil)](../pt-BR/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [简体中文](../zh-Hans/README.md) · [हिन्दी](../hi/README.md) · [العربية](../ar/README.md) · [Bahasa Indonesia](../id/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [All languages](../README.md)

<p align="center"><img src="../../media/branding/research-banner.svg" alt="Cortex Bridge Simon — 本地优先人工智能研究" width="100%"></p>

# Cortex · Bridge · Simon
**面向家庭和小型企业的本地优先人工智能基础设施。**  
独立技术研究 · 巴西 · 2026 年 12 月

[技术作品集（英文 PDF）](../../presentation/Research-Portfolio-v0.3.pdf) · [证据](docs/evidence.md) · [演示](media/README.md) · [路线图](docs/roadmap.md)

> 研究阶段原型。已有台架测试和历史软件测量记录。专用设备、安全局域网、真实模型端到端验收及环境效益尚未验证。

## 生态系统

由用户控制的紧凑型主机可以在本地执行受支持的 AI 工作负载，并为获授权的设备提供服务。可选远程路由须明确选择。我们研究在任务质量相当时的可及性、隐私及环境表现。

| 组件 | 角色 | 证据 |
|---|---|---|
| Simon | 助手、对话、日程及任务控制 | [候选界面和台架检查](media/README.md) |
| Bridge | 经身份验证的本地服务和客户端路由 | [试点和恢复日志](evidence/README.md) |
| Cortex | 智能体工作流、路由及 Gateway | [MCP 和文件交付](evidence/README.md) |
| 专用设备 | 紧凑型商业主机 | [拟议研究](docs/roadmap.md)；尚未建成 |

## 演示

[![Simon 控制中心](../../media/screenshots/Simon-01-Central.png)](media/README.md)

*Simon 候选版本，Linux/Chromium，2026 年 12 月 10 日。界面显示不可用和未验证连接。这不是 Windows 可执行文件的验收结果。*

[**观看/下载原始 16.32 秒视频**](../../media/demonstrations/Simon-interface-em-uso.mp4) · [对话](../../media/screenshots/Simon-02-Conversa.png) · [快捷面板](../../media/screenshots/Simon-03-Painel.png)

视频使用受控模型响应，不能证明实时模型推理或实际音频播放。

## 已记录结果

- Simon：检查了 33 个渲染用例（11 个界面 × 三种宽度）；六次回归运行通过。
- Cortex：针对真实本地 Gateway 测试七项 MCP 工具；此次复测无推理。
- Bridge：十项试点测试通过；记录了 HTTP 503 后无自动重放的恢复。
- 集成：客户端身份、并发请求、重试及界面隔离四组测试记录为 PASS，输出受控。

[选定日志和来源](evidence/README.md) · [完整证据登记表](docs/evidence.md)。本次文档审查未重新运行测试。

## 研究问题

**可及性：** 在质量相当时总成本能否更低？**隐私：** 受支持的敏感工作流能否保持本地执行，并明确授权路由？**环境：** 在什么条件下，每项成功任务的电力及用水相关影响更低？这些是研究假设，而非已验证的节省。

## 文档

| 文档 | 用途 |
|---|---|
| [架构](docs/architecture.md) | 历史、台架及拟议拓扑 |
| [状态](docs/status.md) · [验证](docs/validation-plan.md) | 能力矩阵及验收协议 |
| [安全](docs/privacy-security.md) · [可持续性](docs/sustainability.md) | 威胁模型及测量方法 |
| [路线图](docs/roadmap.md) · [预算](docs/budget.md) | 六个月研究计划及估算成本 |
| [相关工作](docs/related-work.md) · [风险](docs/risks.md) | 定位及局限 |
| [归属](docs/attribution.md) · [参考资料](docs/references.md) | 上游基础及外部来源 |
| [作品集](presentation/README.md) · [变更记录](CHANGELOG.md) | 固定版本 PDF 及文档历史 |

## 来源

由 Zulbrol 维护。个人在 AI 辅助下开发；约六个月、每周十小时为开发者自述估计。现有软件和模型保留各自许可证。本仓库包含公共文档和选定证据，不包含私有源代码、凭据或完整证据档案。

此 AI 辅助技术作品集不是由申请人亲自撰写的资助申请。提交或链接辅助材料前，请确认机构规则。

[2026-12-12 开发检查点](docs/checkpoint-2026-12-12.md)
