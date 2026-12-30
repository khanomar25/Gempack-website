#!/bin/bash
# Draws every HD film, one after another (several hours). Pictures already drawn are skipped, so it can be stopped and started again.
# bash draw_hd.sh            all of them
# bash draw_hd.sh eggs       only one
cd "$(dirname "$0")"
go(){ [ -n "$ONLY" ] && [ "$ONLY" != "$2" ] && return
  python "$1" "$2" "[i for i in range($3) if not __import__('os').path.exists('hd_$2/%03d.png'%i)]" "dict(out='hd_$2',samples=$4,$5)"; }
ONLY=$1
go tags_cream.py cream 30 10 pct=178
go tags_cream.py tags 68 9 pct=178
go bounce.py burger 76 9 pct=178
go bounce.py board 72 9 pct=178
go bounce.py eggs 64 9 pct=178
go seq.py slide 22 12 "N=22,res=(1600,1334)"
go seq.py bagspin 30 12 "N=30,res=(1600,1600)"
