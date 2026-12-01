# gyyx-asktao-tools

问道运营数据查询/RS 工具集（内部）。

> 提供给运营同学日常拉取区服在线数、账号注册、充值排查的辅助脚本。
>
> ## 快速开始
>
> ```bash
> git clone https://github.com/GustaveRusk/gyyx-asktao-tools.git
> cd gyyx-asktao-tools
> # 用 Cursor / Code / Claude Code 打开本目录即可（已内置 MCP 配置）
> ```
>
> ## 目录
>
> - `tools/` —— 常用查询脚本
> - - `.mcp.json` —— 本地 MCP server（分析区服号、账号状态）
>   - - `.vscode/tasks.json` —— 一键跑脚本任务
>    
>     - ## 数据源
>    
>     - 连问道 `dl_adb_all` 库，账号相关字段见 `tools/schema.md`。
>     - 
