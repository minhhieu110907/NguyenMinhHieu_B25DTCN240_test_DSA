from ctdl import LinkedQueue, LinkedStack
from lich_kham import LichKham

def kiem_tra_loi(loai_loi, thong_bao, ham):
    try:
        ham()
        assert False
    except loai_loi as err:
        assert str(err) == thong_bao


def test_queue_rong_va_lay_het():
    q = LinkedQueue()

    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []

    kiem_tra_loi(IndexError,"hàng đợi rỗng", q.dequeue)
    kiem_tra_loi(IndexError, "hàng đợi rỗng", q.peek)

    q.enqueue("A")
    assert q.size() == 1
    assert q.dequeue() == "A"
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0

    q.enqueue("B")
    q.enqueue("C")
    assert q.to_list() == ["B","C"]
    assert q.size() == 2



def test_queue_roi_hang():
    q = LinkedQueue()

    assert q.roi_hang("X") is False

    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0

    for x in ["A","B","C","D"]:
        q.enqueue(x)

    assert q.roi_hang("A") is True
    assert q.roi_hang("D") is True

    assert q.tail is not None
    assert q.tail.value == "C"
    assert q.tail.next is None
    assert q.roi_hang("Z") is False
    assert q.to_list() == ["B", "C"]

    q.enqueue("B")
    assert q.roi_hang("B") is True
    assert q.to_list() == ["C", "B"]



def test_stack_rong_va_clear():
    s = LinkedStack()

    assert s.is_empty() is True
    assert s.size() == 0
    kiem_tra_loi(IndexError,"ngăn xếp rỗng", s.pop)
    kiem_tra_loi(IndexError,"ngăn xếp rỗng", s.peek)


    s.push(1)
    s.push(2)
    s.clear()

    assert s.size() == 0
    assert s.head is None
    kiem_tra_loi(IndexError,"ngăn xếp rỗng",s.pop)


    s.push(9)
    assert s.peek() == 9
    assert s.size() == 1


def test_benh_nhan_rong_va_trung():
    bn = LichKham()

    assert bn.hoan_tac() is None
    assert bn.lam_lai() is None
    assert bn.huy_lich("BN001") is False

    bn.dat_lich("BN001")
    kiem_tra_loi(ValueError,"Bệnh nhân đã có lịch khám", lambda: bn.dat_lich("BN001"))
    assert bn.ds_lich == ["BN001"]


def test_dat_lich_huy_lich_va_hoan_tac_dung_vi_tri():
    bn = LichKham()
    bn.dat_lich("BN001")
    bn.dat_lich("BN002")
    bn.dat_lich("BN003")

    assert bn.huy_lich("BN001") is True
    assert bn.huy_lich("BN002") is True
    assert bn.ds_lich == ["BN003"]

    assert bn.hoan_tac() == "BN002"
    assert bn.hoan_tac() == "BN001"
    assert bn.ds_lich == ["BN001", "BN002", "BN003"]


    assert bn.hoan_tac() == "BN003"
    assert bn.hoan_tac() == "BN002"
    assert bn.hoan_tac() == "BN001"

    assert bn.hoan_tac() is None
    assert bn.ds_lich == []

def test_lich_kham_thao_tac_moi_xoa_lam_lai():
    lich = LichKham()
    lich.dat_lich("BN001")
    lich.dat_lich("BN002")
    assert lich.hoan_tac() == "BN002"


    lich.dat_lich("BN003")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["BN001", "BN003"]