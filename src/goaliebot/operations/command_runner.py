from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from .slack_helpers import (
    append_custom_message,
    compose_goalie_notification,
    perform_slack_rotation_updates,
)
from .summary import print_success_summary
import sys


def run_slack_commands(
    slack_token,
    slack_channels,
    next_goalie,
    next_deputy,
    user_group_id,
    commands,
    cadence,
    custom_message=None,
):
    client = WebClient(token=slack_token)
    base_message = compose_goalie_notification(
        next_goalie, next_deputy, user_group_id, cadence
    )
    chat_message = append_custom_message(base_message, custom_message)
    try:
        perform_slack_rotation_updates(
            client,
            slack_channels,
            user_group_id,
            next_goalie,
            next_deputy,
            base_message,
            chat_message,
            commands,
        )
        print_success_summary(
            next_goalie, next_deputy, slack_channels, user_group_id, commands, cadence
        )
    except SlackApiError as e:
        print(
            "❌ Failed to update Slack state (user group, channel description, or goaliebot notification)."
        )
        print(f"Error: {e.response['error']}")
        sys.exit(1)
