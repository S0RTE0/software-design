from collections import Counter
from pprint import pprint
import achievements
import reports

characters = [

    {"name": "Warrior", "actions": [25, -10, 0, 40, -5]},

    {"name": "Mage", "actions": [35, 0, -20, 50]},

    {"name": "Archer", "actions": [20, -5, 15, 0, 10]}

]

events = [15, -8, 0, 30, -12, 5, 0, -3, 20]

textlog = """
Player1 entered the dungeon.

Player1 attacked the enemy!

Enemy attacked Player1!

Player1 used healing potion.

Player1 defeated the enemy!

Player1 exited the dungeon.

"""


# ------------------------------------------------------------------- #

def analyze_numeric_log(events):
    if not events:
        return {}

    pos_count = 0
    neg_count = 0
    zero_count = 0
    for event in events:
        if event > 0:
            pos_count += 1
        elif event < 0:
            neg_count += 1
        else:
            zero_count += 1
    return {
        "count": len(events),
        "sum": sum(events),
        "avg": sum(events) / len(events),
        "min": min(events),
        "max": max(events),
        "positive": pos_count,
        "negative": neg_count,
        "zeros": zero_count,
    }


def analyze_textlog(log_text):
    lower_text = log_text.lower()
    lines_text = lower_text.split("\n")

    events_list = []
    for line in lines_text:
        if line.strip():
            events_list.append(line.strip())

    char_count = len(lower_text.replace(" ", "").replace("\n", ""))

    word_count = len(lower_text.split())

    player_actions = 0
    enemy_actions = 0

    for line in events_list:
        if line.startswith("player"):
            player_actions += 1
        elif line.startswith("enemy"):
            enemy_actions += 1

    most_common_event = Counter(events_list).most_common(1)[0][0]
    return {
        "char_count": char_count,
        "word_count": word_count,
        "player_lines": player_actions,
        "enemy_lines": enemy_actions,
        "most_common_event": most_common_event
    }


def analyze_characters(characters):
    stats_list = []

    for char in characters:
        current_actions = char["actions"]

        total = sum(current_actions)

        if current_actions:
            avg = total / len(current_actions)
        else:
            avg = 0
        stats_list.append({
            "name": char["name"],
            "total_score": total,
            "avg_score": avg
        })

    return stats_list


def generate_report(events, log_text, characters):
    numeric_stats = analyze_numeric_log(events)
    text_stats = analyze_textlog(log_text)
    char_stats = analyze_characters(characters)

    mvp_data = {}
    if char_stats:
        mvp_data = char_stats[0]
        for char in char_stats:
            if char["avg_score"] > mvp_data["avg_score"]:
                mvp_data = char

    return {
        "numeric_stats": numeric_stats,
        "text_stats": text_stats,
        "char_stats": char_stats,
        "mvp": mvp_data
    }


report = generate_report(events, textlog, characters)
pprint(report, width=70)

char_stats = analyze_characters(characters)
for i in range(len(characters)):
    characters[i]["efficiency"] = char_stats[i]["total_score"]

updated_characters = achievements.assign_achievements(characters)

filtered_characters = []
for char in updated_characters:
    if len(char["achievements"]) > 0:
        filtered_characters.append(char)


def get_efficiency(char):
    return char["efficiency"]


filtered_characters.sort(key=get_efficiency, reverse=True)

reports.write_report(filtered_characters, "report.txt")
