"""Kiểm toán định lượng abstract arXiv:2612.46157 (VISPO).

Chỉ dùng số in trong abstract chính thức: cải thiện tương đối trung bình
13,6% (toán), 5,6% (tổng quát), 10,3% (hallucination) cho VISPO-R trên
các backbone Qwen3-VL; verifier 3 trạng thái support/insufficient/
contradict. Mọi phép tính hữu tỉ chính xác bằng Fraction; đồ chơi tự
dựng ghi rõ là đồ chơi, không phải dữ liệu gốc.
"""
from fractions import Fraction

GAINS = {  # cải thiện tương đối trung bình, phần trăm
    "math": Fraction(136, 10),
    "general": Fraction(56, 10),
    "hallucination": Fraction(103, 10),
}
STATES = ("support", "insufficient", "contradict")


def points_from_relative(baseline_pct: Fraction, gain_pct: Fraction) -> Fraction:
    """Điểm % tuyệt đối tương ứng cải thiện tương đối tại mức nền cho trước."""
    return baseline_pct * gain_pct / 100


def max_baseline(gain_pct: Fraction) -> Fraction:
    """Mức nền tối đa (%) để cải thiện tương đối không vượt trần 100%."""
    return Fraction(10000, 1) / (100 + gain_pct)


def rounding_interval(gain_pct: Fraction) -> tuple[Fraction, Fraction]:
    """Khoảng làm tròn 1 chữ số thập phân: [x-0,05, x+0,05)."""
    return gain_pct - Fraction(1, 20), gain_pct + Fraction(1, 20)


def mean_of_ratios(pairs: list[tuple[Fraction, Fraction]]) -> Fraction:
    """Trung bình các cải thiện tương đối từng benchmark (%)."""
    return sum((new - old) / old * 100 for old, new in pairs) / len(pairs)


def ratio_of_means(pairs: list[tuple[Fraction, Fraction]]) -> Fraction:
    """Cải thiện tương đối của tổng/trung bình gộp (%)."""
    old = sum(p[0] for p in pairs)
    new = sum(p[1] for p in pairs)
    return (new - old) / old * 100


def outlier_average(n_bench: int, gain_pct: Fraction) -> Fraction:
    """Một benchmark gánh toàn bộ trung bình, còn lại 0%: gain cần thiết."""
    return gain_pct * n_bench


def gain_per_cost(gain_pct: Fraction, cost_multiplier: Fraction) -> Fraction:
    """Điểm đúng trên mỗi đơn vị chi phí, chuẩn hoá nền = 1."""
    return (100 + gain_pct) / 100 / cost_multiplier


def breakeven_cost(gain_pct: Fraction) -> Fraction:
    """Hệ số chi phí tối đa để hiệu quả trên chi phí không giảm."""
    return (100 + gain_pct) / 100


def verifier_escape(insufficient_share: Fraction) -> Fraction:
    """Tỉ lệ bước bị verifier né phán quyết (nhãn insufficient)."""
    return insufficient_share


def detection_ceiling(insufficient_share: Fraction) -> Fraction:
    """Trần tỉ lệ bước sai bị bắt nếu mọi nhãn còn lại đều đúng."""
    return 1 - insufficient_share


def category_mean() -> Fraction:
    return sum(GAINS.values()) / len(GAINS)
