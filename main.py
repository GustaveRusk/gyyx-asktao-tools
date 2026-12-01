#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""问道区服数据查询工具 —— 拉取各区服在线规模、开放状态"""
import json
import argparse
import common

API = "https://apicloud.gyyx.cn/gameserver/game"

def get_servers(game_id=2):
    data = common.get(f"{API}/{game_id}/server")
    return json.loads(data)

def show(game_id=2):
    servers = get_servers(game_id)
    for net in servers.get("data", []):
        for s in net.get("serverList", []):
            print(f"[{net['netTypeName']}] {s['serverName']:12s} code={s['code']} open={s['open']}")

def main():
    ap = argparse.ArgumentParser(description="问道区服数据查询")
    ap.add_argument("--game", type=int, default=2, help="游戏ID (默认2=问道)")
    ap.add_argument("--json", action="store_true", help="输出原始JSON")
    args = ap.parse_args()
    if args.json:
        print(json.dumps(get_servers(args.game), ensure_ascii=False, indent=1))
    else:
        show(args.game)

if __name__ == "__main__":
    main()
