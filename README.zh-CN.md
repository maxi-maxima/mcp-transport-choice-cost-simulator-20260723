# MCP Transport Choice Cost Simulator

## 解决的痛点

Teams adopting MCP often choose transports by fashion, then discover token and latency costs after deployment.

## 为什么现在值得做

Search results highlighted MCP vs CLI/token-cost debates and 2026 MCP roadmap items around transport scalability and enterprise readiness.

## 安装与运行

```bash
python -m mcp_transport_choice_cost_simulator_20260723 examples/transports.csv --calls 1000
```

## 示例

```bash
JSON ranks stdio/http/sse by overhead token and latency score.
```

## 自检

```bash
python -m unittest discover -s tests
```

## 路线图

- real trace import
- cost table presets
- CI budget gate

## 许可证

MIT
