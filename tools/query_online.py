#!/usr/bin/env python3
# 拉取区服在线数（示例）
import urllib.request, json
def online_num(server_id):
      u = f"https://apicloud.gyyx.cn/gameserver/game/{server_id}/server"
      return json.load(urllib.request.urlopen(u))
  print(online_num(2))
