from markitdown import MarkItDown
from pathlib import Path

md = MarkItDown()

class MarkdownConverter:
    def __init__(self):
        self.md = MarkItDown()

    def convert_file(self, input_path: str | Path)->str:
        """ Convert the givent document into markdown file """
        return self.md.convert(str(input_path)).text_content