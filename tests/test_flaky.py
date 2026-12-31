import time


def test_depends_on_the_clock():
    # Deliberately flaky: fails when the current millisecond divides by 4.
    assert int(time.time() * 1000) % 4 != 0
