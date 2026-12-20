from typing import Self

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, PositiveInt, SecretStr, model_validator

model_config = ConfigDict(
    extra="forbid",
)


class DiscordEmbedConfig(BaseModel):
    title: str
    """Embed title."""
    description: str
    """Embed description."""
    image: HttpUrl | bytes | None = None
    """Embed image."""

    model_config = model_config


class DiscordConfig(BaseModel):
    api_token: SecretStr
    """Discord API token."""
    channel_id: PositiveInt
    """Discord channel ID for sending notifications."""

    message_text: str = ""
    """Discord message text."""

    image: bytes | None = None
    """Discord message image."""

    embeds: list[DiscordEmbedConfig] = Field(default_factory=list)
    """Discord embeds."""

    roles_to_mention: list[str] = Field(default_factory=list)
    """Roles to be mentioned in Discord message."""
    users_to_mention: list[str] = Field(default_factory=list)
    """Users to be mentioned in Discord message."""

    model_config = model_config

    @model_validator(mode="after")
    def validate_message_content(self) -> Self:
        if not (self.message_text or self.image or self.embeds):
            raise ValueError("Message content can not be empty.")
        return self


class TelegramConfig(BaseModel):
    api_token: SecretStr
    """Telegram Bot API token."""

    chat_id: int
    """Telegram chat ID for sending notifications."""
    message_text: str = ""
    """Telegram message text."""

    image: str | HttpUrl | bytes | None = None
    """Notification image."""
    has_spoiler: bool = False
    """Hide image with spoiler."""

    disable_notification: bool = False
    "Send message without notification."

    model_config = model_config


class VKConfig(BaseModel):
    api_token: SecretStr
    """VK API token."""

    group_id: int
    """VK group ID."""
    message_text: str
    """Message text."""

    model_config = model_config
