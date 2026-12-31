# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Bẫy / lỗi |
|---|---|---|---|
| Xem danh mục | Không có | In danh mục theo giá rồi mã; cuối cùng `Có n phụ kiện` | Danh mục rỗng vẫn in `Có 0 phụ kiện` |
| Ghép vừa đúng | Ngân sách nguyên 1.000–50.000.000, có thể có dấu chấm | In cặp có tổng đúng và số lần tính tổng | Một món hoặc rỗng: không có cặp, 0 bước nếu dưới 2 món; 180.000đ: không ghép một món với chính nó |
| Ghép sát nhất | Ngân sách cùng quy tắc | Cặp có tổng lớn nhất không vượt ngân sách và số tiền dư | Không đủ mua hai món nếu rỗng, một món hoặc ngân sách nhỏ hơn tổng hai món rẻ nhất |
| Thêm phụ kiện | Giá, mã FS + 3 chữ số, tên 1–40 ký tự | Thêm đúng thứ tự theo (giá, mã), in vị trí 1-based | Giá sai, mã sai/trùng hoặc tên sai: báo lỗi, danh mục và tập mã không đổi |
| Thoát | Chọn 5 | In số phụ kiện hiện có và lời chào | — |

Các thông báo lỗi chính xác:
- `Số tiền phải là số nguyên từ 1000 đến 50000000`
- `Mã phụ kiện phải có dạng FS và 3 chữ số`
- `Mã phụ kiện đã có: <mã>`
- `Tên phụ kiện phải có từ 1 đến 40 ký tự`

## 2. Luồng chương trình

1. Tạo danh mục đã xếp tăng dần và tập `codes` chứa các mã hiện có.
2. Hiển thị menu, đọc lựa chọn.
3. Chức năng 1 duyệt danh mục để in.
4. Chức năng 2 kiểm tra ngân sách, gọi `exact_pair`, in cặp và số bước hoặc thông báo không có cặp.
5. Chức năng 3 kiểm tra ngân sách, gọi `closest_pair`, in cặp và phần dư hoặc thông báo không đủ.
6. Chức năng 4 đọc giá, mã, tên; hàm `add_item` kiểm tra toàn bộ trước khi chèn.
7. Chức năng 5 in số lượng và kết thúc. Lỗi dữ liệu chỉ kết thúc thao tác hiện tại, không kết thúc vòng lặp menu.

## 3. Các bước, lưu đồ của exact_pair; chạy tay

**Thuật toán**
- B1: Đặt `lo = 0`, `hi = len(catalog) - 1`, `steps = 0`.
- B2: Khi `lo < hi`, tính tổng giá tại hai đầu và tăng `steps`.
- B3: Nếu tổng bằng ngân sách, trả về hai món và số bước.
- B4: Nếu tổng nhỏ hơn ngân sách, tăng `lo`; nếu lớn hơn, giảm `hi`.
- B5: Nếu hai con trỏ gặp nhau mà chưa tìm thấy, trả về `(None, steps)`.

Lưu đồ:

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[lo = 0; hi = n - 1; steps = 0]
    B --> C{lo < hi?}
    C -- Không --> H[Trả None và steps]
    C -- Có --> D[Tính tổng; tăng steps]
    D --> E{Tổng = ngân sách?}
    E -- Có --> I[Trả cặp và steps]
    E -- Không --> F{Tổng < ngân sách?}
    F -- Có --> G[lo = lo + 1]
    F -- Không --> J[hi = hi - 1]
    G --> C
    J --> C
```

**Chạy tay ngân sách 800.000đ**

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---:|---|---|---:|---|---|
| 1 | FS204 (90k) | FS205 (890k) | 980k | Lớn hơn | hi-- |
| 2 | FS204 (90k) | FS202 (650k) | 740k | Nhỏ hơn | lo++ |
| 3 | FS201 (150k) | FS202 (650k) | 800k | Bằng | Trả cặp |

**Chạy tay ngân sách 180.000đ**

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---:|---|---|---:|---|---|
| 1 | 90k | 890k | 980k | Lớn hơn | hi-- |
| 2 | 90k | 650k | 740k | Lớn hơn | hi-- |
| 3 | 90k | 490k | 580k | Lớn hơn | hi-- |
| 4 | 90k | 390k | 480k | Lớn hơn | hi-- |
| 5 | 90k | 250k | 340k | Lớn hơn | hi-- |
| 6 | 90k | 250k | 340k | Lớn hơn | hi-- |
| 7 | 90k | 150k | 240k | Lớn hơn | hi-- |
| Kết thúc | FS204 | FS204 | — | lo = hi | Dừng, không ghép một món với chính nó |

## 4. Vì sao bỏ được một món

Danh mục phải được xếp tăng dần theo giá (ở đây thứ tự phụ là mã). Khi tổng hai đầu nhỏ hơn ngân sách, giữ nguyên món ở `hi` mà dịch `lo` sang phải là cần thiết: mọi món đứng bên trái `lo` còn rẻ hơn hoặc bằng món cũ ở `lo`, nên ghép chúng với món ở `hi` cũng không thể đạt ngân sách. Khi tổng lớn hơn ngân sách, giữ nguyên món ở `lo` mà dịch `hi` sang trái: mọi món bên phải `hi` còn đắt hơn hoặc bằng món cũ ở `hi`, nên ghép chúng với món ở `lo` cũng vượt ngân sách. Do đó có thể loại một đầu ở mỗi bước mà không bỏ sót nghiệm. Điều kiện cốt lõi là giá đã được sắp xếp không giảm; không cần giá phải khác nhau. Hai con trỏ chỉ xét các chỉ số khác nhau nên không ghép một món với chính nó.

## 5. Thiết kế closest_pair; chạy tay 1.000.000đ

Dùng cùng hai con trỏ. Nếu tổng không vượt ngân sách, cập nhật kỷ lục khi tổng lớn hơn tổng tốt nhất đã lưu, sau đó tăng `lo`: với món `hi` hiện tại, mọi món bên trái `lo` đã có tổng không lớn hơn tổng vừa xét. Nếu tổng vượt ngân sách, giảm `hi` để thử món rẻ hơn. Chỉ cập nhật khi tổng lớn hơn, vì vậy nếu nhiều cặp cùng tổng thì giữ cặp gặp trước.

| Bước | lo | hi | Tổng | Xử lý |
|---:|---|---|---:|---|
| 1 | 90k | 890k | 980k | Không vượt; lưu 980k, lo++ |
| 2 | 150k | 890k | 1.040k | Vượt; hi-- |
| 3 | 150k | 650k | 800k | Không vượt; không đổi kỷ lục, lo++ |
| 4 | 250k FS207 | 650k | 900k | Không vượt; không đổi kỷ lục, lo++ |
| 5 | 250k FS209 | 650k | 900k | Không đổi kỷ lục, lo++ |
| 6 | 390k | 650k | 1.040k | Vượt; hi-- |
| 7 | 390k | 490k | 880k | Không đổi kỷ lục, lo++ |
| Kết thúc | — | — | — | Cặp tốt nhất: 90k + 890k = 980k; dư 20k |

Nếu tổng hai món rẻ nhất vượt ngân sách thì không có cặp hợp lệ. Danh mục có ít hơn hai món cũng trả về `None`.

## 6. Big-O

Gọi `n` là số phụ kiện.

| Thao tác | Độ phức tạp | Giải thích |
|---|---|---|
| `exact_pair` | O(n) thời gian, O(1) bộ nhớ phụ | Mỗi vòng dịch một trong hai con trỏ; tối đa n−1 lần tính tổng |
| `closest_pair` | O(n) thời gian, O(1) bộ nhớ phụ | Cũng chỉ có một vòng while, mỗi bước loại một đầu |
| `add_item` | O(log n) tìm vị trí + O(n) chèn = O(n) | Tìm vị trí bằng tìm kiếm nhị phân; list phải dịch phần tử để chèn |
| Bản thử mọi cặp | O(n²) thời gian | Có thể phải xét n(n−1)/2 cặp |

Với 300.000 phụ kiện, hai hàm ghép chỉ thực hiện tối đa 299.999 lần tính tổng, thay vì gần 45 tỷ cặp của cách thử mọi cặp. Danh mục luôn được duy trì theo (giá, mã), nên có thể tiếp tục dùng hai con trỏ sau mỗi lần thêm.
