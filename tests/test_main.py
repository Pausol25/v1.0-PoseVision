from src.main import should_quit


def test_should_quit_for_q_and_esc() -> None:
    assert should_quit(ord("q")) is True
    assert should_quit(ord("Q")) is True
    assert should_quit(27) is True
    assert should_quit(ord("a")) is False
