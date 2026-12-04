# Bai thuc hanh Python 3 - Quan ly diem sinh vien

## Cach chay trong Visual Studio
1. Mo project Python trong Visual Studio.
2. Them `student_manager.py`, `summary.py`, `students.txt` vao project (Add > Existing Item).
3. Dat `student_manager.py` lam Startup File (nhan chuot phai file > Set as Startup File).
4. Chay bang Ctrl+F5.
5. De chay thong ke, dat `summary.py` lam Startup File va chay Ctrl+F5.

## Chuc nang
- Doc va luu danh sach sinh vien tu students.txt.
- Hien thi danh sach, them sinh vien, tim theo ma.
- Thong ke so sinh vien va diem trung binh.
- Xep loai theo nguong trong bai.
- Luu va thoat.

## Ca kiem thu mau
- T01: 5 sinh vien, diem trung binh 6.70.
- T02: Tim SV003 co diem 9.0; SV999 khong tim thay.
- T03: Them SV006 diem 6.5; xep loai Kha.
- T04: Ma trung, diem -1/11/abc bi tu choi.
- T05: Diem 0, 4.99 -> Yeu; 5, 6.49 -> Trung binh; 6.5, 7.99 -> Kha; 8, 10 -> Gioi.
- T06: Danh sach rong thong bao khong co du lieu; lua chon menu sai duoc yeu cau nhap lai.
- T07: Luu nhieu lan khong tao ban ghi trung.

## Thuat toan tim kiem tuan tu
Duyet tung sinh vien tu dau danh sach. Neu ma sinh vien trung ma can tim thi tra ve ban ghi. Neu duyet het danh sach ma khong co ma trung thi ket luan khong tim thay.

## Loi da phat hien va cach khac phuc
Loi: nhap diem bang chu co the gay ValueError.
Khac phuc: su dung try/except ValueError va thong bao diem phai la mot so.
