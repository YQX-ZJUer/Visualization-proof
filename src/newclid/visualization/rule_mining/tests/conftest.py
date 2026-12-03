import sys
from pathlib import Path

import pytest

# 让 rule_mining 能以顶层包方式导入（from rule_mining import ...）。
# 关键：需要把其父目录 visualization 加入 sys.path，而不是 rule_mining 本身。
# 注意 tests/ 目录刻意不放置 __init__.py，避免 pytest 沿包链一路导入 newclid。
_HERE = Path(__file__).resolve()
sys.path.insert(0, str(_HERE.parents[2]))  # .../visualization  -> rule_mining 可导入
sys.path.insert(0, str(_HERE.parents[1]))  # .../rule_mining     -> 兜底


@pytest.fixture
def row_data():
    """一条合成的数据集行（llm_input_renamed / llm_output_renamed），
    与 generation/dataset/*.jsonl 的行格式一致。"""
    return {
        "llm_input_renamed": (
            "<problem> a : ; b : ; c : perp a b a c [000] ; d : ; "
            "e : eqangle a b c d e [001] ?</problem>"
        ),
        "llm_output_renamed": (
            "<numerical_check> f : cong a b c d [002] ; </numerical_check>"
            "<proof> para a b c d [003] a01 [000] [001] ; "
            "eqratio a b c d e f [004] r34 [003] [002] ; </proof>"
        ),
    }
