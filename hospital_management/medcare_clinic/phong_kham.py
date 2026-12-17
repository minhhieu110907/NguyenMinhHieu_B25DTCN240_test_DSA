"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một phòng khám."""
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 7              # mức độ khẩn cấp từ 7 trở lên (1-10) vào hàng ưu tiên
TOI_DA_UU_TIEN_LIEN_TIEP = 3    # sau 3 bệnh nhân ưu tiên liên tiếp phải gọi 1 bệnh nhân thường (nếu có)
SO_BENH_NHAN_GAN_DAY = 5


def chuan_hoa_ma_bn(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ cái ASCII, dấu -,
    4 chữ số (ví dụ BN-1024). Sai báo ValueError("Mã bệnh nhân không hợp lệ")."""
    ma = text.strip().upper()
    ok = (len(ma) == 7 and ma[:2].isalpha() and ma[:2].isascii()
          and ma[2] == "-" and ma[3:].isdigit())
    if not ok:
        raise ValueError("Mã bệnh nhân không hợp lệ")
    return ma


class PhongKham:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0                                 # số bệnh nhân ưu tiên vừa gọi liên tiếp
        self.gan_day = deque(maxlen=SO_BENH_NHAN_GAN_DAY)   # các bệnh nhân vừa gọi, mới nhất ở cuối

    def _co_trong_hang(self, hang, ma_bn):
        """Kiểm tra ma_bn có trong LinkedQueue hang hay không, O(n)."""
        current = hang.head
        while current is not None:
            if current.value == ma_bn:
                return True
            current = current.next
        return False

    def tiep_nhan(self, ma_bn_text, muc_do_text):
        """Xếp bệnh nhân vào hàng. Mã bệnh nhân chuẩn hoá bằng chuan_hoa_ma_bn.
        Mức độ khẩn cấp là số nguyên 1-10 (sai báo ValueError("Mức độ khẩn cấp phải là số nguyên từ 1 đến 10")).
        Bệnh nhân đã có trong một trong hai hàng báo ValueError("Bệnh nhân đã có trong hàng chờ").
        Mức độ >= NGUONG_UU_TIEN vào hàng ưu tiên.
        Trả về ("uu_tien" hoặc "thuong", mã bệnh nhân đã chuẩn hoá)."""
        ma_bn = chuan_hoa_ma_bn(ma_bn_text)

        if isinstance(muc_do_text, bool):
            raise ValueError("Mức độ khẩn cấp phải là số nguyên từ 1 đến 10")
        if isinstance(muc_do_text, int):
            muc_do = muc_do_text
        elif isinstance(muc_do_text, str):
            s = muc_do_text.strip()
            if not (s.isascii() and s.isdigit()):
                raise ValueError("Mức độ khẩn cấp phải là số nguyên từ 1 đến 10")
            muc_do = int(s)
        else:
            raise ValueError("Mức độ khẩn cấp phải là số nguyên từ 1 đến 10")

        if not (1 <= muc_do <= 10):
            raise ValueError("Mức độ khẩn cấp phải là số nguyên từ 1 đến 10")

        if self._co_trong_hang(self.hang_uu_tien, ma_bn) or self._co_trong_hang(self.hang_thuong, ma_bn):
            raise ValueError("Bệnh nhân đã có trong hàng chờ")

        if muc_do >= NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(ma_bn)
            return ("uu_tien", ma_bn)

        self.hang_thuong.enqueue(ma_bn)
        return ("thuong", ma_bn)

    def goi_kham(self):
        """Gọi bệnh nhân tiếp theo vào phòng khám, trả về mã bệnh nhân; hai hàng đều rỗng trả None.
        Hàng ưu tiên trước, trừ khi đã gọi TOI_DA_UU_TIEN_LIEN_TIEP bệnh nhân ưu tiên liên tiếp và hàng thường có người.
        Gọi một bệnh nhân thường thì đếm liên tiếp về 0. Bệnh nhân được gọi thêm vào gan_day."""
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None

        # Ưu tiên gọi hàng ưu tiên, trừ khi đã gọi đủ ngưỡng liên tiếp và hàng thường có người
        if not self.hang_uu_tien.is_empty() and (
            self._lien_tiep < TOI_DA_UU_TIEN_LIEN_TIEP or self.hang_thuong.is_empty()
        ):
            ma_bn = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1
        else:
            ma_bn = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        self.gan_day.append(ma_bn)
        return ma_bn

    def roi_hang(self, ma_bn_text):
        """Bệnh nhân rời hàng chờ (tìm ở hàng ưu tiên trước, rồi hàng thường). Trả True/False.
        Mã bệnh nhân sai định dạng báo ValueError("Mã bệnh nhân không hợp lệ")."""
        ma_bn = chuan_hoa_ma_bn(ma_bn_text)
        if self.hang_uu_tien.roi_hang(ma_bn):
            return True
        return self.hang_thuong.roi_hang(ma_bn)

    def so_cho(self):
        """Trả về (số bệnh nhân hàng ưu tiên, số bệnh nhân hàng thường)."""
        return (self.hang_uu_tien.size(), self.hang_thuong.size())
