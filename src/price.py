"""二手书折扣计算（待测模块，实验 7 的被测对象）。

业务规则：
  1. 成色折扣：全新 0.9、九成新 0.8、八成新 0.7
  2. 会员折扣：等级 0~3，每级再减 5%（第 3 级即再打 85 折）
  3. 折后价不低于 1 元，结果保留 2 位小数
  4. 非法输入（价格<=0、未知成色、等级越界）抛出 ValueError
"""

CONDITION_RATES = {"全新": 0.9, "九成新": 0.8, "八成新": 0.7}
MIN_PRICE = 1.0
MAX_LEVEL = 3


class BookError(ValueError):
    """业务参数错误。"""


def calc_discount(price, condition, level=0):
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise BookError(f"价格必须是数值，收到 {price!r}")
    if price <= 0:
        raise BookError(f"价格必须大于 0，收到 {price!r}")

    rate = CONDITION_RATES.get(condition)
    if rate is None:
        raise BookError(f"未知成色 {condition!r}，仅支持 {list(CONDITION_RATES)}")

    if not isinstance(level, int) or isinstance(level, bool):
        raise BookError(f"会员等级必须是整数，收到 {level!r}")
    if level < 0 or level > MAX_LEVEL:
        raise BookError(f"会员等级必须在 0~{MAX_LEVEL} 之间，收到 {level}")

    final = price * rate * (1 - level * 0.05)
    return round(max(final, MIN_PRICE), 2)


def total_of(cart, level=0):
    """购物车总价：逐本计算折后价后求和，空车返回 0.0。"""
    if not cart:
        return 0.0
    return round(sum(calc_discount(item["price"], item["condition"], level) for item in cart), 2)
