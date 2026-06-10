import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8",
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed",
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    },
]


def validate(function_input, function_condition):
    """Hàm validate nâng cấp hỗ trợ 3 biến (hàm_check, thông_báo, hàm_ghi_log)."""
    while True:
        try:
            value = function_input()
            check = True

            for idx, error, warming in function_condition:
                if not idx(value):
                    print(f"Lỗi: {error}! Vui lòng nhập lại.")

                    if warming is not None:
                        warming()

                    check = False
                    break

            if check:
                return value

        except ValueError:
            print("Vui lòng nhập lại kiểu dữ liệu hợp lệ!")


def index_match(indexing, match_list):
    """Tìm kiếm vị trí của trận đấu trong danh sách thông qua match_id."""
    list_id = [match["match_id"] for match in match_list]
    if indexing in list_id:
        return list_id.index(indexing)
    else:
        return -1


def status_match(score_A, score_B):
    """Tự động quyết định trạng thái trận đấu dựa trên tỷ số hoặc xác nhận của trọng tài."""
    if score_A > 0 or score_B > 0:
        return "Completed"
    else:
        confirm = (
            input(
                f"Tỷ số đang là {score_A}-{score_B}. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): "
            )
            .strip()
            .lower()
        )
        if confirm == "y":
            return "Completed"
        else:
            return "Pending"


def get_valid_score(team_label):
    """Ép nhập đúng số nguyên >= 0. Bẫy lỗi bằng try...except và ghi log ERROR."""
    while True:
        try:
            score_input = input(f"Nhập điểm {team_label}: ").strip()
            score = int(score_input)

            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue

            return score

        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")


def display_matches(match_list):
    """Chức năng 1: Hiển thị lịch thi đấu & Kết quả."""
    if len(match_list) == 0:
        print("Hiện tại chưa có trận đấu nào trong hệ thống!")
        return
    else:
        print("""--- LỊCH THI ĐẤU & KẾT QUẢ ---
Mã trận   | Đội A           | Đội B           | Tỷ số   | Trạng thái
----------------------------------------------------------------------""")
        for idx in match_list:
            print(
                "{match_id:<9} | {team_a:<15} | {team_b:<15} | {score_a}-{score_b:<5} | {status}".format_map(
                    idx
                )
            )


def add_match(match_list):
    """Chức năng 2: Thêm trận đấu mới với cơ chế bẫy dữ liệu tự động."""
    new_id = validate(
        lambda: input("Nhập mã trận đấu mới: ").strip().upper(),
        [
            (
                lambda x: x != "",
                "Mã trận đấu không được để trống",
                lambda: logging.warning(
                    "User tried to add a match with empty match ID"
                ),
            ),
            (
                lambda x: index_match(x, match_list) == -1,
                "Mã trận đấu này đã tồn tại",
                lambda: logging.warning("Match ID already exists."),
            ),
        ],
    )

    name_team_A = validate(
        lambda: input("Nhập tên đội A: ").strip().upper(),
        [
            (
                lambda x: x != "",
                "Tên đội không được để trống",
                lambda: logging.warning(
                    "User tried to add a match with empty team name."
                ),
            )
        ],
    )

    name_team_B = validate(
        lambda: input("Nhập tên đội B: ").strip().upper(),
        [
            (
                lambda x: x != "",
                "Tên đội không được để trống",
                lambda: logging.warning(
                    "User tried to add a match with empty team name."
                ),
            )
        ],
    )

    score_team_A = 0
    score_team_B = 0
    status = "Pending"

    match_list.append(
        {
            "match_id": new_id,
            "team_a": name_team_A,
            "team_b": name_team_B,
            "score_a": score_team_A,
            "score_b": score_team_B,
            "status": status,
        }
    )

    print(f"Thành công! Đã thêm trận đấu {new_id}")
    logging.info(f"Match {new_id} added successfully")


def update_match(match_list):
    """Chức năng 3: Cập nhật tỷ số trận đấu và tự động cập nhật trạng thái."""
    new_id = validate(
        lambda: input("Nhập mã trận đấu cần cập nhật: ").strip().upper(),
        [
            (
                lambda x: x != "",
                "Mã trận đấu không được để trống",
                lambda: logging.warning(
                    "User tried to update a match with empty match ID"
                ),
            ),
            (
                lambda x: index_match(x, match_list) != -1,
                "Mã trận đấu này không tồn tại trên hệ thống",
                lambda: logging.warning("User tried to update non-existing match "),
            ),
        ],
    )

    index = index_match(new_id, match_list)
    match = match_list[index]

    print(f"\nTrận đấu: {match['team_a']} vs {match['team_b']} ({match['status']})")

    score_A = get_valid_score(match["team_a"])
    score_B = get_valid_score(match["team_b"])

    match["score_a"] = score_A
    match["score_b"] = score_B
    match["status"] = status_match(score_A, score_B)

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {new_id}.")
    logging.info(f"Match {new_id} score updated successfully")


def determine_winner(match):
    if match["status"] != "Completed":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]
    elif match["score_a"] < match["score_b"]:
        return match["team_b"]
    else:
        return "Draw"


#   "match_id": "M02",
#         "team_a": "JDG",
#         "team_b": "BLG",
#         "score_a": 0,
#         "score_b": 0,
#         "status": "Pending"
def generate_report(match_list):
    print("--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    list_status = [match["status"] for match in match_list]

    if list_status.count("Completed") == 0:
        print("\nChưa có trận đấu nào hoàn thành.")
        print("Tổng số trận đã hoàn thành: 0\n")
    else:
        completed_count = 0

        for match in match_list:
            if match["status"] == "Completed":
                completed_count += 1
                winner = determine_winner(match)

                print(
                    f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}"
                )

        print(f"\nTổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report")


def main():
    while True:
        choice = validate(
            lambda: int(
                input("""
    ===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====
    1. Hiển thị lịch thi đấu & Kết quả
    2. Thêm trận đấu mới
    3. Cập nhật tỷ số trận đấu
    4. Báo cáo thống kê
    5. Thoát chương trình
    ================================================== 
    Chọn chức năng (1-5): """)
            ),
            [(lambda x: 0 < x <= 5, "Menu không tồn tại", None)],
        )

        match choice:
            case 1:
                display_matches(matches)
                logging.info("User viewed the match list.")

            case 2:
                print("\n--- THÊM TRẬN ĐẤU MỚI ---")
                add_match(matches)

            case 3:
                print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
                update_match(matches)

            case 4:
                generate_report(matches)

            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                logging.info("System shutdown.")
                break


main()
