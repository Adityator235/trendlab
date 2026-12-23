"""The guard rails block what they should, with a reason we can log."""

from bot.safety import Safety


def test_disallowed_symbol_blocked():
    ok, reason = Safety().check("QQQ", "buy", "d1", {})
    assert not ok and "allowed list" in reason


def test_duplicate_blocked():
    s = Safety()
    ok1, _ = s.check("SPY", "buy", "d1", {})
    ok2, _ = s.check("SPY", "buy", "d1", {})
    assert ok1 and not ok2


def test_position_limit_blocks_extra_buy():
    ok, reason = Safety(max_positions=1).check("SPY", "buy", "d1", {"SPY": 1})
    assert not ok and "limit" in reason