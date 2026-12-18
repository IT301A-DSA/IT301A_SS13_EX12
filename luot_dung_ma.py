"""Sổ lượt dùng mã khuyến mãi Xanh SM."""


def normalize(text):
    """Bỏ khoảng trắng hai đầu và viết hoa."""
    return text.strip().upper()


class PromoBook:
    def __init__(self):
        self._remaining = {}
        self._used = set()

    def add_code(self, code, max_uses):
        code = normalize(code)
        if code in self._remaining:
            return "Mã đã tồn tại: %s" % code
        if not isinstance(max_uses, int) or isinstance(max_uses, bool) or max_uses < 1:
            return "Số lượt không hợp lệ: %s" % max_uses
        self._remaining[code] = max_uses
        return "Đã thêm mã %s (%d lượt)" % (code, max_uses)

    def use(self, customer, code):
        customer, code = normalize(customer), normalize(code)
        if code not in self._remaining:
            return "Mã không tồn tại: %s" % code
        pair = (customer, code)
        if pair in self._used:
            return "%s đã dùng mã %s" % (customer, code)
        if self._remaining[code] == 0:
            return "Mã %s đã hết lượt" % code
        self._remaining[code] -= 1
        self._used.add(pair)
        return "Áp dụng %s cho %s (còn %d lượt)" % (code, customer, self._remaining[code])

    def remaining(self, code):
        return self._remaining.get(normalize(code), -1)


if __name__ == "__main__":
    book = PromoBook()
    print(book.add_code("XANH50", 2))
    print(book.add_code("xanh50 ", 5))
    print(book.add_code("SANBAY", 0))
    print(book.use("KH001", "XANH50"))
    print(book.use("kh001", " xanh50"))
    print(book.use("KH002", "XANH50"))
    print(book.use("KH003", "XANH50"))
    print(book.use("KH003", "TET2026"))
    print("Còn lại:", book.remaining("XANH50"), book.remaining("TET2026"))
