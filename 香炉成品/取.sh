#!/bin/sh
# 取：解开本机平台之香炉成品至 香炉成品/解/<平台>/，供各验器自寻。
# 用法：sh 香炉成品/取.sh        （已解则先核印再重解）
# 退出码：0 ＝ 已解；2 ＝ 本机平台无成品；1 ＝ 印不合或解不开。
set -eu
D=$(cd "$(dirname "$0")" && pwd)
case "$(uname -s)-$(uname -m)" in
  Darwin-arm64) P=macos-arm64 ;;
  Linux-aarch64|Linux-arm64) P=linux-arm64 ;;
  Linux-x86_64|Linux-amd64) P=linux-x86_64 ;;
  *) echo "〔无成品〕本机平台 $(uname -s)-$(uname -m) 暂无香炉成品"; exit 2 ;;
esac
F="$D/香炉-$P.tgz"
[ -f "$F" ] || { echo "〔无成品〕$F 不在"; exit 2; }
# 择算印之器：先问有无，不靠管道之退出码（管道只报末一节，前节不在亦不觉）。
if command -v sha256sum >/dev/null 2>&1; then sum() { sha256sum "$1" | cut -d' ' -f1; }
elif command -v shasum >/dev/null 2>&1; then sum() { shasum -a 256 "$1" | cut -d' ' -f1; }
else echo "❗ 本机无 sha256sum 亦无 shasum，无从核印"; exit 1; fi
A=$(sum "$F"); B=$(cut -d' ' -f1 "$F.sha256")
[ -n "$A" ] && [ "$A" = "$B" ] || { echo "❗ 印不合：$F（算得 ${A:-空}·所记 $B）"; exit 1; }
mkdir -p "$D/解"
tar -xzf "$F" -C "$D/解"
[ -x "$D/解/香炉-$P/香炉" ] || { echo "❗ 解开后不见 香炉-$P/香炉"; exit 1; }
echo "已解：$D/解/香炉-$P/香炉"
