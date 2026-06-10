import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched" # Tuyển thủ dự bị
    }
]


def calculate_actual_pay(player_dict):
    try:
        if player_dict["status"] == "Active":
            return player_dict["salary"]
        
        elif player_dict["status"] == "Benched":
            return player_dict["salary"] * 0.5
        
        else:
            return 0.0
        
    except KeyError as e:
        logging.error(f"Missing key while calculating pay: {e}")
        return 0.0

def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return
    
    print("--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print("ID   | Tên tuyển thủ        | Vị trí       | Lương     | Trạng thái")
    
    for player in roster_list:
        try:
            name = player["name"]
            if player.get("status") == "Benched":
                name += " [DỰ BỊ]"
                
            print(f"{player['player_id']} | {name} | {player['role']} | {player['salary']} | {player.get('status','Unknown')}")
        
        except KeyError as e:
            logging.error(f"Missing key in roster: {e}")
    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    for player in roster_list:
        if player["player_id"].upper() == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return
        
    name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()
    
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))
            if salary <= 0:
                raise ValueError
            
            break
        except ValueError:
            print("Lương phải là số dương. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")
            
    roster_list.append({"player_id": player_id, "name": name, "role": role, "salary": salary, "status": "Active"})
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI ---")
    
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    player = next((p for p in roster_list if p["player_id"].upper() == player_id), None)
    
    if not player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return
    
    print(f"Tuyển thủ: {player['name']} | Vị trí: {player['role']} | Lương: {player['salary']} | Trạng thái: {player['status']}")
    choice = input("Bạn muốn cập nhật (1: Lương, 2: Trạng thái): ")
    
    match choice:
        case "1":
            while True:
                try:
                    new_salary = float(input("Nhập mức lương mới: "))
                    if new_salary <= 0:
                        raise ValueError
                    old_salary = player["salary"]
                    player["salary"] = new_salary
                    print(f"Thành công: Đã cập nhật lương cho {player_id}.")
                    logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                    break
                except ValueError:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
        case "2":
            new_status = input("Chọn trạng thái mới (Active/Benched): ").strip().title()
            if new_status in ["Active", "Benched"]:
                old_status = player["status"]
                player["status"] = new_status
                print(f"Thành công: Đã cập nhật trạng thái cho {player_id}.")
                logging.info(f"Updated player {player_id} status from {old_status} to {new_status}")
            else:
                print("Trạng thái không hợp lệ.")
        case _:
            print("Lựa chọn không hợp lệ.")

def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    total = 0.0
    print("ID   | Tên tuyển thủ   | Trạng thái | Lương gốc | Lương thực nhận")
    for player in roster_list:
        try:
            actual_pay = calculate_actual_pay(player)
            print(f"{player['player_id']} | {player['name']} | {player['status']} | {player['salary']} | {actual_pay}")
            total += actual_pay
        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(f"Missing key while generating payroll report: {e}")
            return
    print(f"Tổng quỹ lương hàng tháng: {total}")
    logging.info(f"Generated monthly payroll report. Total: {total}")


def main():
    while True:
        print(" HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS ")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                display_roster(roster)
                
            case "2":
                sign_player(roster)
                
            case "3":
                update_player_status(roster)
                
            case "4":
                generate_payroll_report(roster)
                
            case "5":
                print("Thoát hệ thống.")
                logging.info("System exited.")
                break
            case _:
                print("Lựa chọn không hợp lệ.")

    main()
