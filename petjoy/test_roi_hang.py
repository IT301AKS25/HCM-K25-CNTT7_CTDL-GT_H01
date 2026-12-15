"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    # Xóa thú cưng cuối hàng
    assert q.roi_hang("C") is True

    # Kiểm tra hàng còn A, B
    assert q.to_list() == ["A", "B"]

    # Kiểm tra tail đã cập nhật thành B
    assert q.tail.value == "B"
    assert q.tail.next is None

    # Thử thêm thú cưng mới để kiểm tra tail
    q.enqueue("D")
    assert q.to_list() == ["A", "B", "D"]

    assert q.size() == 3


def test_roi_thu_cung_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    # Xóa thú cưng đầu hàng
    assert q.roi_hang("A") is True

    # Kiểm tra head đã chuyển sang B
    assert q.head.value == "B"
    assert q.to_list() == ["B", "C"]

    # Kiểm tra tail vẫn là C
    assert q.tail.value == "C"

    assert q.size() == 2
