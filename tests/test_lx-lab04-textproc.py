from lx_lab04_textproc import LOG, grep, count, field, levels, hosts_with_error


def test_낱말이_든_줄만_고른다():
    assert len(grep(LOG, "ERROR")) == 3


def test_고른_줄은_원본_그대로다():
    assert grep(LOG, "결제")[0].endswith("code=51")


def test_없는_낱말이면_빈_리스트():
    assert grep(LOG, "없는낱말") == []


def test_줄_수를_센다():
    assert count(LOG, "INFO") == 3
    assert count(LOG, "WARN") == 2


def test_칸을_꺼낸다():
    line = "2026-09-15 09:13:01 ERROR DB 연결 실패 host=db-01"
    assert field(line, 0) == "2026-09-15"
    assert field(line, 2) == "ERROR"


def test_단계별로_센다():
    assert levels(LOG) == {"INFO": 3, "WARN": 2, "ERROR": 3}


def test_에러가_난_호스트를_모은다():
    assert hosts_with_error(LOG) == ["db-01"]


def test_호스트는_중복_없이():
    # db-01 이 두 번 나오지만 한 번만 담긴다
    assert len(hosts_with_error(LOG)) == 1
