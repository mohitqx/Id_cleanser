def cleaner(text):
    return text.strip()


def parser(text):
    return text.split("_")


def format_name(name):
    return name.replace("-", " ").title()


def get_clean_id(id_part):
    return id_part.replace("ID:", "")


messy_id = "   ID:9921_user_ALEX-SMITH_2026   "

step1_clean = cleaner(messy_id)
parts = parser(step1_clean)

final_id = get_clean_id(parts[0])
final_name = format_name(parts[2])
final_year = parts[3]

print(f"Member: {final_name} (ID: {final_id}) registered for {final_year}.")
