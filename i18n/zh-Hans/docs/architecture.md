[English / original](../../../docs/architecture.md) · [简体中文](../README.md) · [语言](../../README.md)

# 架构和数据边界

## 历史基线

```mermaid
flowchart LR
    S[历史 Simon] -. 本地文本备用路线 .-> G[Cortex Gateway]
    S -. 远程语音 .-> R[云服务商]
    C[Cortex 桌面端] --> G
    B[Bridge 回环试点] --> G
    G --> L[本地运行时]
    G -. 已配置路由 .-> R
```

这是此前记录的设计，不是最新集成版本的证据。

## 12 月台架

```mermaid
flowchart LR
    S[Simon 候选版本 / Chromium] --> B[Bridge 监听器]
    B --> G[本地 Gateway]
    C[Cortex 测试客户端] --> G
    M[MCP 工具] --> G
    G --> T[受控推理测试夹具]
    S -. 独立台架 .-> P[Piper PCM / 测试音频接收端]
```

已记录的客户端隔离、恢复和工具测试针对台架候选版本，未必是同一修订。MCP 复测未涉及推理。本地语音合成单独测试。见[证据](evidence.md)。

## 拟议专用设备

```mermaid
flowchart LR
    D[获授权的 LAN 客户端] --> A[经身份验证的访问]
    subgraph Host[拟议紧凑型主机]
    A --> S[Simon]
    S --> B[Bridge]
    B --> C[Cortex 和 Gateway]
    C --> L[本地推理]
    C --> M[本地存储]
    end
    C -. 明确批准的远程请求 .-> R[可选云服务]
```

设备无需取代路由器。操作系统、硬件和访问协议尚待选择。管理端点应保持私有；局域网本身不是可信边界。

| 数据 | 预期策略 | 验证 |
|---|---|---|
| 提示词和附件 | 选定时保持本地；禁止静默远程回退 | 受控台架；真实模型数据外发测试待完成 |
| 记忆 | 明确选择、本地持久化、删除 | 05D 台架；Obsidian 待验证 |
| 凭据 | 受保护本地存储；不进入日志 | 合成令牌；最终审查待完成 |
| 任务结果 | 会话隔离和明确重试 | 台架通过；原生集成待验证 |
| 外部调用 | 明确授权目的地和费用 | 服务商集成待完成 |

见[安全](privacy-security.md)及[验证](validation-plan.md)。
