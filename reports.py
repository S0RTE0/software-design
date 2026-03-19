def write_report(player_list, file_name):
    with open(file_name, 'w', encoding='utf-8') as log_file:
        log_file.write("--- Game Session Report ---\n")

        for player in player_list:
            log_file.write("Character: " + player["name"] + "\n")
            log_file.write("Status: Alive\n")

            if len(player["achievements"]) > 0:
                badges_text = ", ".join(player["achievements"])
            else:
                badges_text = "None"

            log_file.write("Achievements: " + badges_text + "\n")
            log_file.write("Efficiency: " + str(player["efficiency"]) + "\n")
            log_file.write("---------------------------\n")
