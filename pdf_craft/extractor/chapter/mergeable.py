import re

from ...language import is_latin_letter
from ...markdown.paragraph import HTMLTag, flatten
from .chapter import BlockMember
from .content import Content, first, last

# 句尾标识符号
# to see https://github.com/opendatalab/MinerU/blob/fa1149cd4abf9db5e0f13e4e074cdb568be189f4/mineru/utils/span_pre_proc.py#L247
_LINE_STOP_FLAGS = (
    ".",
    "!",
    "?",
    "。",
    "！",
    "？",
    ")",
    "）",
    ";",
    "；",
    "]",
    "】",
    "}",
    ">",
    "》",
)

# 收尾引号：只有收束整句时才算句尾。
# `"Hello,"` 后接 `she said` 是同一句被断开，引号前的逗号已经说明了这一点。
_QUOTE_STOP_FLAGS = (
    "\"",
    "”",
)

_SENTENCE_STOP_FLAGS = (
    ".",
    "!",
    "?",
    "。",
    "！",
    "？",
)

# 续行标识符号
_LINE_CONTINUE_FLAGS = (
    "[",
    "【",
    "{",
    "<",
    "《",
    "、",
    ",",
    "，",
)

# 连接符号（用于跨行单词拼接）
LINK_FLAGS = (
    "‐",
    "‑",
    "‒",
    "–",
    "—",
    "―",
)

# 维度一：编号形式
_NUMBER_FORMS = (
    r"\d+",  # 阿拉伯数字: 1, 2, 10, 100
    r"[IVXLC]+",  # 大写罗马数字: I, II, III, IV, V, ..., XXX
    r"[ivxlc]+",  # 小写罗马数字: i, ii, iii, iv, v, ..., xxx
    r"[一二三四五六七八九十百]+",  # 中文数字: 一, 二, 十, 十九, 九十九（不校验语法）
)

# 维度二：包裹/分隔符形式 (左边界, 右边界)
_NUMBER_WRAPPERS = (
    (r"\(", r"\)"),  # 半角圆括号: (1), (I), (一)
    (r"（", r"）"),  # 全角圆括号: （1）, （I）, （一）
    (r"\[", r"\]"),  # 方括号: [1], [I], [一]
    (r"<", r">"),  # 尖括号: <1>, <I>, <一>
    ("", r"\."),  # 点号: 1., I., 一.
    ("", r"\)"),  # 右括号: 1), I), 一)
    ("", r"、"),  # 中文顿号: 1、, I、, 一、
)

_NUMBERING_PATTERNS = tuple(
    re.compile(f"^{left}{form}{right}")
    for form in _NUMBER_FORMS
    for left, right in _NUMBER_WRAPPERS
)


def _trailing_text(content: Content) -> str:
    """返回段落末尾的连续文本，跨内联节点拼接。

    引号常常和它前面的话不在同一个节点里：`He said “<em>Go.</em>”` 的收尾引号
    是一个独立字符串节点。只看 `last()` 取到的那个字符串会丢掉 `<em>` 里的内容，
    所以这里按文档顺序收集末尾的文本节点，遇到非文本节点（图表等）就停止。
    """
    parts: list[str] = []
    for child in reversed(list(flatten(content))):
        if not isinstance(child, str):
            break
        parts.append(child)
    return "".join(reversed(parts))


# too see https://github.com/opendatalab/MinerU/blob/fa1149cd4abf9db5e0f13e4e074cdb568be189f4/mineru/backend/pipeline/para_split.py#L253
def check_mergeable(
    content1: list[str | BlockMember | HTMLTag[BlockMember]],
    content2: list[str | BlockMember | HTMLTag[BlockMember]],
) -> bool:
    # 从 content 中提取文本
    text1 = last(content1)
    text2 = first(content2)

    # 必须都是字符串才能判断
    if not isinstance(text1, str) or not isinstance(text2, str):
        return False

    text1_stripped = text1.rstrip()
    text2_stripped = text2.lstrip()

    if not text1_stripped or not text2_stripped:
        return False

    # 条件1：前一个段落如果以句尾符号结尾，说明是完整段落，不应合并
    if text1_stripped.endswith(_LINE_STOP_FLAGS):
        return False

    # 条件1b：收尾引号只在它收束整句时才算句尾。
    # `"…?"` 是完整的对话段；`"Hello,"` 后面还有 `she said`，属于同一句被断开。
    # 引号可能和内联节点分开（`He said “<em>Go.</em>”` 的 `”` 是独立节点），
    # 所以引号前的文本要跨节点回看，不能只看 `last()` 取到的那一个字符串。
    if text1_stripped.endswith(_QUOTE_STOP_FLAGS):
        if _trailing_text(content1).rstrip().removesuffix(text1_stripped[-1]).rstrip().endswith(_SENTENCE_STOP_FLAGS):
            return False

    # 条件2：前一个段落结束的符号明显表明句子未结束，则必须合并
    if text1_stripped.endswith(_LINE_CONTINUE_FLAGS):
        return True

    # 条件3：如果 text1 结尾是拉丁字母 + `-`，text2 开头是拉丁字母，则允许合并（跨段单词拼接）
    if (
        is_latin_letter(text2[0])
        and len(text1) >= 2
        and text1[-1] in LINK_FLAGS
        and is_latin_letter(text1[-2])
    ):
        return True

    # 条件4：下一个段落如果以编号开头，说明是新的编号段落，不应合并
    for pattern in _NUMBERING_PATTERNS:
        match = pattern.match(text2_stripped)
        if match and (len(content2) > 1 or bool(text2_stripped[match.end() :].strip())):
            return False

    return True
