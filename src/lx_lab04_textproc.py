# `grep` 과 파이프가 하는 일을 손으로 만들어 봅니다.
# 셸에서 한 줄로 치는 것을 파이썬으로 쓰면, 그 한 줄이 무엇을 하는지 확실해집니다.

LOG = """2026-09-15 09:12:03 INFO  로그인 성공 user=minsu
2026-09-15 09:12:44 WARN  느린 응답 1520ms path=/api/orders
2026-09-15 09:13:01 ERROR DB 연결 실패 host=db-01
2026-09-15 09:13:02 INFO  재시도 1/3 host=db-01
2026-09-15 09:13:05 ERROR DB 연결 실패 host=db-01
2026-09-15 09:14:20 INFO  로그인 성공 user=yeonwoo
2026-09-15 09:15:00 ERROR 결제 거절 user=yeonwoo code=51
2026-09-15 09:16:11 WARN  느린 응답 2100ms path=/api/pay"""


def grep(text: str, word: str):
    """그 낱말이 든 줄만 골라 리스트로 돌려줍니다. `grep 낱말` 과 같습니다."""
    line = text.splitlines()
    if word in line:
        return line


def count(text: str, word: str) -> int:
    """그 낱말이 든 줄이 몇 개인가. `grep -c 낱말` 과 같습니다."""
    return len(grep(text, word))


def field(line, n):
    """공백으로 나눈 n 번째 칸(0부터). `awk '{print $n}'` 과 같습니다."""
    pass


def levels(text):
    """단계별로 몇 줄인지 세어 딕셔너리로 돌려줍니다.

    `awk '{print $3}' | sort | uniq -c` 가 하는 일입니다.
    """
    pass


def hosts_with_error(text: str):
    """ERROR 줄에서 host=... 값만 모읍니다. 중복 없이, 나온 순서대로."""
    pass
