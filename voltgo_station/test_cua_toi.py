"""Bộ kiểm thử đơn vị cho Phần 1 (FR-01 đến FR-03)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("X") is False

    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    try:
        q.peek()
        assert False, "Phải báo IndexError khi peek hàng rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_va_lay_het_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    # Thêm lại sau khi đã lấy hết
    q.enqueue("B")
    q.enqueue("C")
    assert q.size() == 2
    assert q.to_list() == ["B", "C"]
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_cac_vi_tri():
    # Rời phần tử duy nhất
    q1 = LinkedQueue()
    q1.enqueue("X")
    assert q1.roi_hang("X") is True
    assert q1.is_empty() is True
    assert q1.size() == 0
    assert q1.head is None and q1.tail is None

    # Rời đầu, cuối, giữa và phần tử không tồn tại
    q2 = LinkedQueue()
    for x in ["A", "B", "C", "D", "B"]:
        q2.enqueue(x)
    assert q2.roi_hang("A") is True
    assert q2.to_list() == ["B", "C", "D", "B"]
    assert q2.size() == 4
    assert q2.head.value == "B"

    # Rời B đầu tiên (giữ lại B ở cuối)
    assert q2.roi_hang("B") is True
    assert q2.to_list() == ["C", "D", "B"]
    assert q2.size() == 3

    # Rời B ở cuối -> tail cập nhật về D
    assert q2.roi_hang("B") is True
    assert q2.to_list() == ["C", "D"]
    assert q2.tail.value == "D"
    assert q2.size() == 2

    # Rời phần tử không có
    assert q2.roi_hang("Z") is False
    assert q2.to_list() == ["C", "D"]
    assert q2.size() == 2

    # Thêm tiếp sau khi roi_hang ở cuối để kiểm tra tail
    q2.enqueue("E")
    assert q2.to_list() == ["C", "D", "E"]
    assert q2.tail.value == "E"


def test_stack_bien_va_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    for fn in (s.pop, s.peek):
        try:
            fn()
            assert False, "Phải báo IndexError khi ngăn xếp rỗng"
        except IndexError as e:
            assert str(e) == "ngăn xếp rỗng"

    s.push(10)
    assert s.size() == 1
    assert s.peek() == 10
    assert s.pop() == 10
    assert s.is_empty() is True
    assert s.size() == 0

    s.push(1)
    s.push(2)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    s.push(3)
    assert s.peek() == 3
    assert s.size() == 1


def test_lich_sac_dat_trung_va_huy_khong_co():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt trùng"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
    assert lich.ds_lich == ["51K-111.11"]

    # Hoàn tác sau lỗi đặt trùng vẫn phải hoàn tác lần đặt hợp lệ trước đó
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []


def test_lich_sac_hoan_tac_lam_lai_va_thao_tac_moi():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ phần tử ở giữa (vị trí 1)
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác huỷ -> khôi phục đúng vị trí 1
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại huỷ
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác rồi thực hiện thao tác mới -> mất hàng chờ làm lại
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-444.44")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33", "51K-444.44"]
