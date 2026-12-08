def to_int(value, name="key"):
    """Chuyển value sang số nguyên, báo lỗi dễ hiểu nếu không hợp lệ."""
    if isinstance(value, bool):
        raise ValueError(f"{name} phải là một số nguyên")
    if isinstance(value, float) and value.is_integer():
        return int(value)
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        raise ValueError(f"{name} phải là một số nguyên") from None
