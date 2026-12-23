from pathlib import Path

from .test_lx_lab07_script import run


def test_인자가_없으면_사용법을_찍는다():
    code, out = run()
    assert code == 2
    assert "사용법" in out


def test_없는_폴더면_알려준다():
    code, out = run("이런폴더는없다")
    assert code == 1
    assert "없는 폴더" in out


def test_txt_파일을_센다(tmp_path):
    for name in ("a.txt", "b.txt", "c.md"):
        (tmp_path / name).write_text("x")
    code, out = run(str(tmp_path))
    assert code == 0
    assert "2" in out


def test_비어있으면_영개():
    empty = Path(__file__).parent / "_empty"
    empty.mkdir(exist_ok=True)
    code, out = run(str(empty))
    assert code == 0
    assert "0" in out
