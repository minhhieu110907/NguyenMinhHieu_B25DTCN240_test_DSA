"""Phần 1 (AI-0): lịch khám trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichKham:
    def __init__(self):
        self.ds_lich = []              # mã bệnh nhân theo thứ tự lượt khám
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, ma_bn):
        """Thêm ma_bn vào cuối danh sách, ghi ("dat", ma_bn).
        Đã có trong danh sách thì báo ValueError("Bệnh nhân đã có lịch khám"), không ghi gì."""
        for bn in self.ds_lich:
            if bn == ma_bn:
                raise ValueError("Bệnh nhân đã có lịch khám")

        else:
            self.ds_lich.append(ma_bn)
            self._lich_su.push(("dat",ma_bn))
            self._lam_lai.clear()

    def huy_lich(self, ma_bn):
        """Bỏ ma_bn khỏi danh sách, ghi ("huy", ma_bn, vi_tri), trả True. Không có thì trả False."""
        for index,bn in enumerate(self.ds_lich):
            if bn == ma_bn:
                self.ds_lich.pop(index)
                self._lich_su.push(("huy",bn, index))
                self._lam_lai.clear()

                return True
        return False
        

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả mã bệnh nhân.
        Không có thì trả None."""
        if self._lich_su.is_empty():
            return None
        
        action = self._lich_su.pop()

        if action[0] == "huy":
            self.ds_lich.insert(action[2],action[1])

        elif action[0] == "dat":
            self.ds_lich.remove(action[1])

        self._lam_lai.push(action)
        return action[1]



    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả mã bệnh nhân. Không có thì trả None."""
        if self._lam_lai.is_empty():
            return None

        action = self._lam_lai.pop()

        if action[0] == "huy":
            self.ds_lich.pop(action[2])

        elif action[0] == "dat":
            self.ds_lich.append(action[1])

        self._lich_su.push(action)
        return action[1]
