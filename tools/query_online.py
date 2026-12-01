#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按区服拉在线数据，调试用。"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import common


def online(game_id=2):
    url = "%s/gameserver/game/%d/server" % (common.API_HOST, game_id)
    return json.loads(common.get(url))


def main():
    gid = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    data = online(gid)
    txt = json.dumps(data, ensure_ascii=False, indent=1)
    print(txt[:3000])


if __name__ == "__main__":
    main()
