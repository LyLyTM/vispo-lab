# vispo-lab

Kiểm toán định lượng abstract arXiv:2612.46157 — *VISPO:
Verification-State-Aware Policy Optimization for Reliable Multimodal
Reasoning* (Yanhui Zhang, Yuchen Zhang, Yue Zhuo, Cangqi Zhou, nộp
29/12/2026). Chỉ đọc abstract chính thức, không chạy mô hình gốc; số
hữu tỉ chính xác bằng `Fraction` cộng đồ chơi tự dựng, thư viện chuẩn
thuần.

## Khẳng định gốc trong abstract

VISPO huấn luyện một verifier tác tử thu thập bằng chứng bằng công cụ
và phán quyết từng bước suy luận theo ba trạng thái **support /
insufficient / contradict**, kèm giải thích; phân phối lại advantage
theo vùng để gán credit theo trạng thái. Pipeline hai tác tử khai thác
ví dụ khó, kiểm chứng bằng công cụ, lọc quỹ đạo thành dữ liệu FGMV.
VISPO-R xếp chồng phản hồi verifier lặp lại với gán advantage phân cấp.
Kết quả headline: VISPO-R cải thiện các backbone Qwen3-VL với cải
thiện **tương đối trung bình 13,6%** (suy luận toán), **5,6%** (suy
luận tổng quát), **10,3%** (benchmark hallucination). Abstract không
in điểm tuyệt đối, tên/số benchmark, kích thước backbone, độ chính
xác của verifier, cỡ FGMV, số vòng lặp/chi phí công cụ, hay ablation
tách VISPO khỏi VISPO-R.

## Phát hiện

- **Tương đối không có nền thì không đọc được độ lớn:** +13,6% ở nền
  30/50/70% là +4,08/+6,80/+9,52 điểm — chênh 2,33 lần giữa hai đầu
  chỉ vì mức nền không in. Trần nền suy ra: toán tối đa 88,03%, tổng
  quát 94,70%, hallucination 90,66% (nếu metric càng cao càng tốt).
- **"Trung bình" không rõ trung bình của cái gì:** đồ chơi 10→20 và
  90→90 cho trung bình tỉ lệ +50% nhưng gộp chỉ +10%. Abstract không
  nói trung bình trên benchmark, trên backbone, hay trên ô
  benchmark×backbone, và trọng số ra sao.
- **Outlier gánh được trung bình:** với 5 benchmark, bốn cái 0% và
  một cái +68% vẫn cho đúng +13,6% toán; tổng quát chỉ cần một cái
  +28%. Số benchmark không in nên độ phân tán không kiểm được.
- **Chênh lệch giữa nhóm lớn:** toán gấp 17/7 ≈ 2,43 lần tổng quát,
  hallucination gấp 1,84 lần tổng quát; trung bình ba nhóm 9,83% là
  con số tự gộp không có trong abstract và phụ thuộc cách chia nhóm.
- **Chi phí vòng lặp không in, hòa vốn rất thấp:** hiệu quả trên chi
  phí chỉ không giảm nếu tổng chi phí tăng tối đa 1,136x (toán) /
  1,056x (tổng quát) / 1,103x (hallucination). Nếu verifier + công cụ
  + vòng lặp làm chi phí gấp đôi, hiệu quả/chi phí còn 0,568/0,528/
  0,552 lần nền. Abstract không in số vòng hay chi phí.
- **Verifier 3 trạng thái có cửa né:** nhãn *insufficient* cho phép
  không phán quyết; đồ chơi: nếu 80% bước bị gắn insufficient, trần
  tỉ lệ bắt bước sai là 20% kể cả khi phần còn lại đúng hết. Abstract
  không in độ chính xác verifier hay phân bố ba nhãn.
- **Headline là VISPO-R, không phải VISPO:** ba thành phần xếp chồng
  (verifier, phản hồi lặp, advantage phân cấp) không có ablation
  trong abstract nên đóng góp từng phần không tách được; hướng cải
  thiện hallucination (điểm cao hơn hay tỉ lệ ảo giác thấp hơn) cũng
  không nói rõ.

## Chạy

```bash
python3 -m unittest -v   # 11 test
python3 benchmark.py     # 6 bảng
```

## English summary

Quantitative audit of the arXiv:2612.46157 abstract (VISPO): exact
rational arithmetic on the reported average relative gains
(13.6/5.6/10.3%), showing baseline dependence, mean-of-ratios vs
ratio-of-means ambiguity, outlier-carried averages, low cost
break-even multipliers for the iterative verifier, and the
insufficient-label escape hatch. Abstract only; no original model run.
