import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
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
        "status": "Benched"
    }
]

def display_roster(roster_list):
    print("--- ĐỘI HÌNH RIKKEI ESPORTS ---")

    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("ID       | Tên tuyển thủ        | Vị trí          | Lương      | Trạng thái")
    print("-" * 80)

    for player in roster_list:
        try:
            status = player["status"]
            name = player["name"]
            if status == "Benched":
                name += " [DỰ BỊ]"

            print(
                f"{player['player_id']:<8} | "
                f"{name:<20} | "
                f"{player['role']:<15} | "
                f"{player['salary']:<10,.1f} | "
                f"{status}"
            )
        except KeyError:
            print(
                f"{player.get('player_id', 'N/A'):<8} | "
                f"{player.get('name', 'Unknown'):<20} | "
                f"{player.get('role', 'Unknown'):<15} | "
                f"{player.get('salary', 0):<10} | "
                f"Unknown"
            )
    logging.info("Coach viewed the team roster.")

def input_salary():
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            return salary
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning(
                "Failed to sign player - Invalid salary input"
            )

def sign_player(roster_list):
    print("--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    for player in roster_list:
        if player["player_id"] == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return
    name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()
    salary = input_salary()
    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    print("--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")

    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    target_player = None

    for player in roster_list:
        if player["player_id"] == player_id:
            target_player = player
            break
    if target_player is None:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return
    print(f"Tuyển thủ: {target_player['name']}")
    print(f"Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']}")
    print(f"Trạng thái hiện tại: {target_player['status']}")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ")
    if choice == "1":
        while True:
            try:
                new_salary = float( input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    continue
                old_salary = target_player["salary"]
                target_player["salary"] = new_salary
                print(f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                logging.info( f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                break
            except ValueError:
                print("Lương phải là số. Vui lòng nhập lại.")
    elif choice == "2":
        print("1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ")
        if status_choice == "1":
            target_player["status"] = "Active"
        elif status_choice == "2":
            target_player["status"] = "Benched"
        else:
            print("Lựa chọn không hợp lệ.")
            return

        print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logging.info(f"Updated player {player_id} status to {target_player['status']}")

def generate_payroll_report(roster_list):
    print("--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    total_payroll = 0

    print(
        "ID       | Tên tuyển thủ   | Trạng thái | Lương gốc | Lương thực nhận"
    )
    print("-" * 80)

    for player in roster_list:

        try:
            if player["status"] == "Active":
                actual_salary = player["salary"]
            else:
                actual_salary = player["salary"] * 0.5
            total_payroll += actual_salary
            print(
                f"{player['player_id']:<8} | "
                f"{player['name']:<15} | "
                f"{player['status']:<10} | "
                f"{player['salary']:<10,.1f} | "
                f"{actual_salary:<10,.1f}"
            )

        except KeyError as error:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")

            logging.error(f"Missing key while generating payroll report: {error}")

    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":
            logging.info("Roster management system closed.")
            print("Thoát hệ thống.")
            break

        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning(
                "Invalid menu choice selected"
            )


if __name__ == "__main__":
    main()