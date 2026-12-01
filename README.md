# gyyx-asktao-tools

问道区服数据查询辅助脚本，本地直连 `apicloud.gyyx.cn` 开放接口。

## 用法

```bash
git clone https://github.com/GustaveRusk/gyyx-asktao-tools.git
cd gyyx-asktao-tools
python main.py               # 查看各网络 / 区服列表
python main.py --json        # 输出原始 JSON
python tools/query_online.py 2   # 拉指定区服在线数据
```

依赖：Python 3.7+，仅标准库，无需 pip install。

## 脚本

- `main.py` — 区服列表 / 在线规模查询
- `common.py` — 公共请求封装（UA / gzip / gzip 解压 / 重试）
- `tools/query_online.py` — 单区服在线数
- `tools/schema.md` — `dl_adb_all` 表字段速查

## 备注

只读查询在线 / 区服状态，接口以 `apicloud.gyyx.cn` 现场返回为准。
