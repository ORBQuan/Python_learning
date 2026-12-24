from typing import Literal


# Literal 后面跟着一个列表，用于限定返回结果必须是列表中的元素
Status = Literal["pending", "running", "finished", "failed"]
def classify(question: str) -> Status:
    return "running"