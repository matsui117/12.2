def calculate_discount(subtotal: int, is_member: bool) -> int:
    """小計（円）と会員かどうかを受け取り、割引額（円）を返す。"""
    if not is_member:
        return 0

    # TODO: 会員の割引額を、小計と適用条件から求めて返す。
    raise NotImplementedError("会員の割引を実装してください")
