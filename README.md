# MCP Transport Choice Cost Simulator

Teams adopting MCP often choose transports by fashion, then discover token and latency costs after deployment.

## Why now

Search results highlighted MCP vs CLI/token-cost debates and 2026 MCP roadmap items around transport scalability and enterprise readiness.

## Install and run

```bash
python -m mcp_transport_choice_cost_simulator_20260723 --help
python -m mcp_transport_choice_cost_simulator_20260723 examples/transports.csv --calls 1000
```

## Example

```bash
JSON ranks stdio/http/sse by overhead token and latency score.
```

## Self-check

```bash
python -m unittest discover -s tests
```

## Roadmap

- real trace import
- cost table presets
- CI budget gate

## License

MIT
