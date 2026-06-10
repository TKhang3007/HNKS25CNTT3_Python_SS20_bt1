# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

def calculate_kda(kills, assists, deads):
    kda = (int(kills) + int(assists)) / int(deads)
    return kda

def in_danh_sach(danh_sach):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player_stats in danh_sach:
        try:
            name_esport = player_stats[0]
            kill = player_stats[1]
            dead = player_stats[2]
            assists = player_stats[3]
            kda = calculate_kda(kill, assists, dead)
        except ZeroDivisionError:
            print(f"{player_stats[0]}: KDA Hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"{player_stats[0]}: Lỗi dữ liệu không hợp lệ!")
            continue
        print("Tuyển thủ", name_esport, "có chỉ số KDA là:", kda)

in_danh_sach(data)