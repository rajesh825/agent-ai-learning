from lesson_01.app import read_root


def test_root():
    r = read_root()
    assert r["status"] == "ok"
