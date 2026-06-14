import logging

logging.basicConfig(
    filename="tournament_app.log",
    filemode="a",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding="utf-8"
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def display_matches(match_list):
    logging.info("User viewed the match list.")

    print("--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    header = f"{'Mã trận':<10} | {'Đội A':<10} | {'Đội B':<10} | {'Tỷ số':<8} | {'Trạng thái':<12}"
    print(header)
    print('-'*len(header))
    for match in match_list:
        score = f"{match['score_a']}-{match['score_b']}"
        print(f"{match['match_id']:<10} | {match['team_a']:<10} | {match['team_b']:<10} | {score:<8} | {match['status']:<12}")

display_matches(matches)
