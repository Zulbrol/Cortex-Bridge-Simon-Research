[Original EN](../../../../../evidence/simon/memory-r02/README.md) · [PT-BR](../../../../../evidence/simon/memory-r02/LEIA-ME.pt-BR.md)

# Simon R02 — 对话记忆与 Obsidian

2026 年 12 月 11 日（UTC）复现台架测试：真实 Python 主机与 SQLite 验证重启后持久化、相关事实检索、纠正、遗忘、关闭及容量限制。真实界面启用记忆并在重启后把相关上下文传给下一请求；使用 Bridge 测试替身，无 Qwen 推理。合成 vault 创建两篇 Markdown 笔记与一条真实链接；验证重命名、遗忘、防覆盖及保留无关笔记。检索 p95 为 1.85 ms（80 条事实、300 次查询），不含生成。

Windows：操作者报告 R02 与旧版并存安装；重启后回忆身份事实，并在使用已存名称时识别测试项目的雨量传感器。拼写错误触发澄清；遗忘项目后不再返回该事实。操作者确认 Obsidian 两笔记关系图。没有可独立复现的 Windows 日志。

待验证：拼写容错、自然实际语音（操作者否决现有质量）、真实模型延迟、完整 Windows 验收、离线路由审计和图像生成基准。

## 原始日志与范围

- [HTTP](../../../../../evidence/simon/memory-r02/memoria_http.log)
- [UI → Bridge](../../../../../evidence/simon/memory-r02/memoria_conversa.log)
- [Obsidian](../../../../../evidence/simon/memory-r02/obsidian_memory.log)
- [Scope](../../../../../evidence/simon/memory-r02/scope.txt)

Windows build SHA-256: `998ed07e305549e23c9d35b32b37d04be7ab09a22f15c61cbf2cdcba630c3ac8`.
