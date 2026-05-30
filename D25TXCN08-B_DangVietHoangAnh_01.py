students = []
 
def calc_gpa(math, phy, chem):
    return round((math + phy + chem) / 3, 2)
 
def get_rank(gpa):
    if gpa < 5.0:
        return "Yeu"
    elif gpa < 7.0:
        return "Trung Binh"
    elif gpa < 8.0:
        return "Kha"
    else:
        return "Gioi"
 
def input_score(subject):
    while True:
        raw = input(f"  Diem {subject}: ")
        try:
            score = float(raw)
            if 0 <= score <= 10:
                return score
            print("  Diem phai tu 0 den 10, nhap lai!")
        except:
            print("  Vui long nhap so, nhap lai!")
 
def find_by_id(sid):
    for s in students:
        if s["id"].lower() == sid.lower():
            return s
    return None
 
def print_table(lst):
    if len(lst) == 0:
        print("  (Danh sach trong)")
        return
    print(f"\n  {'STT':<5} {'Ma SV':<10} {'Ho va Ten':<22} {'Toan':>5} {'Ly':>5} {'Hoa':>5} {'DTB':>6}  Xep loai")
    print("  " + "-" * 68)
    for i in range(len(lst)):
        s = lst[i]
        print(f"  {i+1:<5} {s['id']:<10} {s['name']:<22} {s['math']:>5.1f} {s['phy']:>5.1f} {s['chem']:>5.1f} {s['gpa']:>6.2f}  {s['rank']}")
    print(f"\n  Tong: {len(lst)} sinh vien")
 
# ---------- features ----------
 
def show():
    print("\n=== DANH SACH SINH VIEN ===")
    print_table(students)
 
def add():
    print("\n=== THEM SINH VIEN ===")
    while True:
        sid = input("  Ma SV: ").strip()
        if sid == "":
            print("  Ma SV khong duoc de trong!")
        elif find_by_id(sid) != None:
            print("  Ma SV da ton tai!")
        else:
            break
 
    name = input("  Ho va Ten: ").strip()
    while name == "":
        print("  Ten khong duoc de trong!")
        name = input("  Ho va Ten: ").strip()
 
    math = input_score("Toan")
    phy  = input_score("Ly")
    chem = input_score("Hoa")
    gpa  = calc_gpa(math, phy, chem)
 
    s = {"id": sid, "name": name, "math": math, "phy": phy, "chem": chem, "gpa": gpa, "rank": get_rank(gpa)}
    students.append(s)
    print(f"  => Da them '{name}' | DTB: {gpa} | Xep loai: {s['rank']}")
 
def update():
    print("\n=== CAP NHAT SINH VIEN ===")
    sid = input("  Nhap Ma SV can cap nhat: ").strip()
    s = find_by_id(sid)
    if s == None:
        print("  Khong tim thay!")
        return
 
    print(f"  Tim thay: {s['name']} | DTB: {s['gpa']} ({s['rank']})")
    print("  Nhap diem moi (Enter de giu nguyen):")
 
    raw = input(f"  Diem Toan [{s['math']}]: ").strip()
    if raw != "":
        s["math"] = input_score("Toan (nhap lai)")
 
    raw = input(f"  Diem Ly [{s['phy']}]: ").strip()
    if raw != "":
        s["phy"] = input_score("Ly (nhap lai)")
 
    raw = input(f"  Diem Hoa [{s['chem']}]: ").strip()
    if raw != "":
        s["chem"] = input_score("Hoa (nhap lai)")
 
    s["gpa"]  = calc_gpa(s["math"], s["phy"], s["chem"])
    s["rank"] = get_rank(s["gpa"])
    print(f"  => Cap nhat xong! DTB moi: {s['gpa']} | Xep loai: {s['rank']}")
 
def delete():
    print("\n=== XOA SINH VIEN ===")
    sid = input("  Nhap Ma SV can xoa: ").strip()
    s = find_by_id(sid)
    if s == None:
        print("  Khong tim thay!")
        return
 
    print(f"  Tim thay: {s['name']}")
    confirm = input("  Ban co chac muon xoa? (y/n): ").strip().lower()
    if confirm == "y":
        students.remove(s)
        print(f"  => Da xoa '{s['name']}'.")
    else:
        print("  Huy xoa.")
 
def search():
    print("\n=== TIM KIEM SINH VIEN ===")
    print("  1. Tim theo Ma SV")
    print("  2. Tim theo Ten (gan dung)")
 
    match input("  Chon: ").strip():
        case "1":
            sid = input("  Ma SV: ").strip()
            result = [s for s in students if s["id"].lower() == sid.lower()]
        case "2":
            kw = input("  Ten: ").strip().lower()
            result = [s for s in students if kw in s["name"].lower()]
        case _:
            print("  Lua chon khong hop le!")
            return
 
    print(f"\n  Tim thay {len(result)} ket qua:")
    print_table(result)
 
def sort_list():
    print("\n=== SAP XEP DANH SACH ===")
    print("  1. Theo DTB (giam dan)")
    print("  2. Theo Ten (A-Z)")
 
    match input("  Chon: ").strip():
        case "1":
            students.sort(key=lambda s: s["gpa"], reverse=True)
            print("  => Da sap xep theo DTB giam dan.")
        case "2":
            students.sort(key=lambda s: s["name"].lower())
            print("  => Da sap xep theo Ten A-Z.")
        case _:
            print("  Lua chon khong hop le!")
            return
 
    print_table(students)
 
def stats():
    print("\n=== THONG KE DIEM TRUNG BINH ===")
    if len(students) == 0:
        print("  Danh sach trong.")
        return
 
    gioi = kha = tb = yeu = 0
    for s in students:
        if s["rank"] == "Gioi":
            gioi += 1
        elif s["rank"] == "Kha":
            kha += 1
        elif s["rank"] == "Trung Binh":
            tb += 1
        else:
            yeu += 1
 
    total = len(students)
    print(f"\n  {'Xep loai':<14} {'So luong':>9} {'Ti le':>8}")
    print("  " + "-" * 34)
    print(f"  {'Gioi':<14} {gioi:>9} {gioi/total*100:>7.1f}%")
    print(f"  {'Kha':<14} {kha:>9} {kha/total*100:>7.1f}%")
    print(f"  {'Trung Binh':<14} {tb:>9} {tb/total*100:>7.1f}%")
    print(f"  {'Yeu':<14} {yeu:>9} {yeu/total*100:>7.1f}%")
    print("  " + "-" * 34)
    print(f"  {'Tong':<14} {total:>9}")
 
def best_worst():
    print("\n=== DIEM CAO NHAT / THAP NHAT ===")
    if len(students) == 0:
        print("  Danh sach trong.")
        return
 
    max_gpa = students[0]["gpa"]
    min_gpa = students[0]["gpa"]
    for s in students:
        if s["gpa"] > max_gpa:
            max_gpa = s["gpa"]
        if s["gpa"] < min_gpa:
            min_gpa = s["gpa"]
 
    top = [s for s in students if s["gpa"] == max_gpa]
    bot = [s for s in students if s["gpa"] == min_gpa]
 
    print(f"\n  CAO NHAT (DTB = {max_gpa}):")
    print_table(top)
    print(f"\n  THAP NHAT (DTB = {min_gpa}):")
    print_table(bot)
 
def classify():
    print("\n=== PHAN LOAI HOC LUC ===")
    if len(students) == 0:
        print("  Danh sach trong.")
        return
 
    gioi = [s for s in students if s["rank"] == "Gioi"]
    kha  = [s for s in students if s["rank"] == "Kha"]
    tb   = [s for s in students if s["rank"] == "Trung Binh"]
    yeu  = [s for s in students if s["rank"] == "Yeu"]
 
    print(f"\n  [Gioi      (>= 8.0)] — {len(gioi)} sinh vien")
    print_table(gioi)
    print(f"\n  [Kha       (7.0-7.9)] — {len(kha)} sinh vien")
    print_table(kha)
    print(f"\n  [Trung Binh(5.0-6.9)] — {len(tb)} sinh vien")
    print_table(tb)
    print(f"\n  [Yeu       (< 5.0)  ] — {len(yeu)} sinh vien")
    print_table(yeu)
 
# ---------- main ----------
 
def menu():
    print("\n" + "=" * 38)
    print("       QUAN LY SINH VIEN")
    print("=" * 38)
    print("  1. Hien thi danh sach")
    print("  2. Them sinh vien")
    print("  3. Cap nhat sinh vien")
    print("  4. Xoa sinh vien")
    print("  5. Tim kiem sinh vien")
    print("  6. Sap xep danh sach")
    print("  7. Thong ke diem TB")
    print("  8. Diem cao nhat / thap nhat")
    print("  9. Phan loai hoc luc")
    print("  0. Thoat")
    print("=" * 38)
 
while True:
    menu()
    match input("  Chon: ").strip():
        case "1": show()
        case "2": add()
        case "3": update()
        case "4": delete()
        case "5": search()
        case "6": sort_list()
        case "7": stats()
        case "8": best_worst()
        case "9": classify()
        case "0":
            print("TThoat chuong trinh!")
            break
        case _:
            print("  Lua chon khong hop le!")
            continue