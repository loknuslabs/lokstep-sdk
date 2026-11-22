from typing import Literal

RichTextFormatEnum = Literal["html", "markdown"]

RICH_TEXT_FORMAT_ENUM_VALUES: set[RichTextFormatEnum] = {
    "html",
    "markdown",
}


def check_rich_text_format_enum(value: str) -> RichTextFormatEnum:
    if value in RICH_TEXT_FORMAT_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RICH_TEXT_FORMAT_ENUM_VALUES!r}")
