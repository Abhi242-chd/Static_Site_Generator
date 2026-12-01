from enum import Enum


class TextType(Enum):
    PLAIN = 'text (plain)'

    BOLD = '**Bold text**'

    ITALIC = '_Italic text_'

    CODE_TEXT = '`Code text`'

    LINKS = '[anchor text](url)'

    IMAGE = '![alt text](url)'

class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, value: object) -> bool:
        return self.text == object.text and self.text_type.value == object.text_type.value and self.url == object.url

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
        
