"""In 6 bảng kiểm toán từ số abstract arXiv:2612.46157."""
from fractions import Fraction

from vispo_lab import (
    GAINS, breakeven_cost, category_mean, detection_ceiling, gain_per_cost,
    max_baseline, mean_of_ratios, outlier_average, points_from_relative,
    ratio_of_means,
)


def f(x: Fraction, nd: int = 4) -> str:
    return f"{float(x):.{nd}f}"


print("Bảng 1: cải thiện tương đối -> điểm % theo mức nền (không in)")
for name, g in GAINS.items():
    row = "  ".join(f"nền {b}%: +{f(points_from_relative(Fraction(b), g),2)} điểm"
                    for b in (30, 50, 70))
    print(f"  {name:14s} +{f(g,1)}%  {row}  trần nền {f(max_baseline(g),2)}%")

print("Bảng 2: trung bình tỉ lệ vs tỉ lệ của trung bình (đồ chơi)")
pairs = [(Fraction(10), Fraction(20)), (Fraction(90), Fraction(90))]
print(f"  10->20 và 90->90: trung bình tỉ lệ {f(mean_of_ratios(pairs),1)}%, "
      f"gộp {f(ratio_of_means(pairs),1)}%")

print("Bảng 3: một benchmark outlier gánh trung bình (còn lại 0%)")
for n in (3, 5, 8):
    print(f"  {n} benchmark: toán cần +{f(outlier_average(n, GAINS['math']),1)}%, "
          f"tổng quát +{f(outlier_average(n, GAINS['general']),1)}%")

print("Bảng 4: tỉ lệ giữa ba nhóm và trung bình ba nhóm")
print(f"  toán/tổng quát {f(GAINS['math']/GAINS['general'])}x, "
      f"hallucination/tổng quát {f(GAINS['hallucination']/GAINS['general'])}x, "
      f"trung bình 3 nhóm {f(category_mean(),3)}%")

print("Bảng 5: chi phí vòng lặp verifier (không in số vòng/chi phí)")
for name, g in GAINS.items():
    print(f"  {name:14s} hòa vốn chi phí {f(breakeven_cost(g))}x; "
          f"chi phí 2x -> hiệu quả/chi phí {f(gain_per_cost(g, Fraction(2)))}")

print("Bảng 6: verifier né phán quyết bằng nhãn insufficient (đồ chơi)")
for share in (Fraction(0), Fraction(2, 5), Fraction(4, 5), Fraction(1)):
    print(f"  insufficient {f(share*100,0)}%: trần bắt bước sai "
          f"{f(detection_ceiling(share)*100,0)}%")
