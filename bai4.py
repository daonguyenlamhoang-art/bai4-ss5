'''
1. Phan tich Input / Output

Input:
- branch_count: so luong chi nhanh
- student_count: so hoc vien di hoc cua tung lop

Du lieu deu la kieu int.

Output:
- In trang thai cua tung lop hoc
- Bao loi neu nhap du lieu khong hop le


2. Huong giai quyet

- Nhap so luong chi nhanh
- Moi chi nhanh co 2 lop hoc
- Dung vong lap for de duyet tung chi nhanh
- Ben trong dung tiep vong lap for de duyet tung lop

- Moi lop:
    + Nhap so hoc vien di hoc
    + Neu so hoc vien < 0:
        -> Bao loi
        -> Nhap lai bang while
    + Neu so hoc vien = 0:
        -> Bao lop vang toan bo
        -> continue de bo qua danh gia
    + Neu so hoc vien >= 20:
        -> Lop hoc on dinh
    + Nguoc lai:
        -> Lop can duoc nhac nho theo doi



'''

branch_count = int(input("Nhap so luong chi nhanh: "))

for branch in range(1, branch_count + 1):

    print(f"\nChi nhanh {branch}")

    for classroom in range(1, 3):

        while True:

            student_count = int(
                input(
                    f"Nhap so hoc vien di hoc cua lop {classroom}: "
                )
            )

            if student_count < 0:
                print("So hoc vien khong hop le. Vui long nhap lai.")

            else:
                break

        if student_count == 0:
            print("Lop vang toan bo. Bo qua kiem tra trang thai.")
            continue

        if student_count >= 20:

            print(
                f"Chi nhanh {branch} - Lop {classroom}: Lop hoc on dinh"
            )

        else:

            print(
                f"Chi nhanh {branch} - Lop {classroom}: Lop can duoc nhac nho theo doi"
            )