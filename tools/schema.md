# dl_adb_all 速查

## account（账号）
| 字段 | 说明 |
|---|---|
| account | 账号名 |
| password | 密码 (MD5) |
| blocked_time | 封禁到期时间戳，0 = 正常 |
| gold_coin / silver_coin | 金 / 银币 |
| coinpwd | 元宝锁密码 |
| unlock | 解锁标记 |
| tradelock | 交易锁 |
| permitip / permitid | IP / 设备白名单 |
| privilege | 权限位（hex8） |
| checksum | 校验串 |

## server（区服）
- `gameId=2` 问道，82 个区服
- `serverId` / `serverName` / `open` 字段见 `main.py` 输出

## 备注
checksum 由账号、密码、权限位、时间戳等字段拼接后取 MD5 大写，
改任何一列都要重算，否则 GM 后台回写会校验失败。
