import unittest

from pdf_craft.expression import ExpressionKind
from pdf_craft.extractor.chapter import InlineExpression, SourceTextFragment, TextFlowItem
from pdf_craft.markdown.paragraph import parse_raw_markdown
from pdf_craft.markdown.render.layouts import render_paragraph


class TestParagraphRender(unittest.TestCase):
    def test_line_break_before_inline_formula_becomes_space(self):
        formula = InlineExpression(ExpressionKind.INLINE_DOLLAR, "x")

        self.assertEqual(_render(["the value of\n", formula, " is\nknown"]), "the value of $x$ is known")

    def test_line_break_before_tag_becomes_space(self):
        self.assertEqual(_render(parse_raw_markdown("see\n<b>this</b>\npage")), "see <b>this</b> page")
        self.assertEqual(_render(parse_raw_markdown("中文\n<b>中文</b>")), "中文<b>中文</b>")

    def test_space_before_line_break_is_not_doubled(self):
        formula = InlineExpression(ExpressionKind.INLINE_DOLLAR, "x")

        self.assertEqual(_render(parse_raw_markdown("see \n<b>this</b>")), "see <b>this</b>")
        self.assertEqual(_render(["value \n", formula]), "value $x$")

    def test_less_than_sign_in_text_is_not_a_tag(self):
        self.assertEqual(_render(["数值\n< 5"]), "数值 < 5")
        self.assertEqual(_render(parse_raw_markdown("数值\n< 5")), "数值 < 5")


def _render(content) -> str:
    fragment = SourceTextFragment(page_index=1, source_order=0, bbox=(0, 0, 1, 1), content=content)
    return "".join(render_paragraph(TextFlowItem("body", -1, [fragment]), toc_level=0))


if __name__ == "__main__":
    unittest.main()
