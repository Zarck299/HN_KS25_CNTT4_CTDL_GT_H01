"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue
import pytest


def test_roi_may_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("BH-01")
    q.enqueue("BH-02")
    q.enqueue("BH-03")

    assert q.roi_hang("BH-03") is True
    assert q.to_list() == ["BH-01", "BH-02"]
    assert q.size() == 2
    assert q.peek() == "BH-01"
    assert q.tail is not None and q.tail.value == "BH-02"
    q.enqueue("BH-04")
    assert q.to_list() == ["BH-01", "BH-02", "BH-04"]
    assert q.size() == 3


def test_roi_may_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("BH-01")
    q.enqueue("BH-02")

    assert q.roi_hang("BH-01") is True
    assert q.to_list() == ["BH-02"]
    assert q.size() == 1
    assert q.peek() == "BH-02"
    assert q.roi_hang("BH-02") is True
    assert q.is_empty() is True
    assert q.to_list() == []
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    with pytest.raises(IndexError):
        q.peek()