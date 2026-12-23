# 이 랩은 **자기 컴퓨터에서** 돌립니다. 브라우저에는 셸이 없습니다.
#
#   1. 아래 solution.py 와 tests/ 를 자기 작업 폴더에 받습니다
#   2. 같은 폴더에 `backup.sh` 를 직접 만듭니다
#   3. `uv run pytest` 로 채점합니다
#
# backup.sh 가 해야 할 일
#   - 인자 하나(폴더 이름)를 받는다
#   - 그 폴더가 없으면 "없는 폴더입니다" 를 찍고 1 로 끝낸다
#   - 있으면 그 안의 .txt 파일 개수를 세어 "txt 파일 N개" 를 찍는다
#   - 인자가 없으면 "사용법: backup.sh <폴더>" 를 찍고 2 로 끝낸다
#
# 이 파일은 고치지 않습니다. 채점기가 backup.sh 를 부릅니다.

import subprocess
from pathlib import Path


def run(*args):
    """backup.sh 를 부르고 (돌아온 값, 찍힌 것) 을 돌려줍니다."""
    result = subprocess.run(
        ["bash", str(Path(__file__).parent / "backup.sh"), *args],
        capture_output=True,
        text=True,
    )
    return result.returncode, result.stdout.strip()
