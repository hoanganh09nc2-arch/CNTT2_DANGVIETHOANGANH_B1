"""Bảng tin thông báo khóa học của Rikkei Learn (bài thực hành về nhà, Session 08).

Thông báo mới nhất đứng đầu (head), cũ nhất đứng cuối (tail).
Chạy thử: python bang_tin.py
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value          
        self.next = next


class NoticeBoard:
    """Danh sách liên kết đơn có head, tail và size (số thông báo đang hiện)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def post(board, notice_id):
    """Đăng thông báo mới lên đầu bảng tin trong O(1)."""
    node = Node(notice_id, board.head)    
    board.head = node
    if board.tail is None:               
        board.tail = node
    board.size += 1


def latest(board, k):
    """Trả list mã của tối đa k thông báo đầu bảng tin, theo thứ tự; không làm đổi bảng tin."""
    result = []
    current = board.head
    while current is not None and len(result) < k:
        result.append(current.value)
        current = current.next
    return result


def pin(board, notice_id):
    """Ghim: chuyển thông báo notice_id đầu tiên lên đầu bảng tin. Có thì trả True, không có thì trả False.

    Thông báo đã ở đầu thì giữ nguyên và trả True. Không tạo node mới.
    """
    if board.head is None:
        return False
    if board.head.value == notice_id:     
        return True
    prev = board.head
    while prev.next is not None:
        if prev.next.value == notice_id:
            node = prev.next
            prev.next = node.next         
            if node is board.tail:        
                board.tail = prev
            node.next = board.head        
            board.head = node
            return True
        prev = prev.next
    return False


def archive_old(board, keep):
    """Giữ lại keep thông báo đầu bảng tin, cắt phần còn lại. Trả list mã đã cắt theo thứ tự trên bảng tin.

    keep = 0 thì cắt hết; keep lớn hơn hoặc bằng số thông báo thì không cắt gì, trả list rỗng.
    """
    if keep >= board.size:                
        return []
    if keep == 0:                        
        cut = board.head
        board.head = None
        board.tail = None
    else:
        last_kept = board.head
        for _ in range(keep - 1):        
            last_kept = last_kept.next
        cut = last_kept.next
        last_kept.next = None
        board.tail = last_kept
    board.size = keep
    removed = []
    while cut is not None:
        removed.append(cut.value)
        cut = cut.next
    return removed



ANSWERS = {
    "post": "O(1)",                 
    "pin_xau_nhat": "O(n)",         
    "archive_old": "O(n)",          
    "list_post_dau": "O(n)",        
}


if __name__ == "__main__":
    board = NoticeBoard()
    for nid in ["TB101", "TB102", "TB103", "TB104", "TB105"]:
        post(board, nid)
    print(board.to_text(), "| size:", board.size)
    print("3 tin mới nhất:", latest(board, 3))
    print("ghim TB101:", pin(board, "TB101"), "|", board.to_text(), "| tail:", board.tail.value)
    print("lưu trữ:", archive_old(board, 2), "|", board.to_text(), "| size:", board.size)
