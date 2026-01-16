from goaliebot.operations.slack_helpers import append_custom_message


def test_append_custom_message_returns_original_when_none():
    message = "Base message"
    assert append_custom_message(message, None) == message


def test_append_custom_message_returns_original_when_whitespace_only():
    message = "Base message"
    assert append_custom_message(message, "   \n  ") == message


def test_append_custom_message_appends_trimmed_message():
    message = "Base message"
    custom_message = "  Hello team!  "
    assert append_custom_message(message, custom_message) == "Base message\nHello team!"
