class GameSession:
    def __init__(self, session_id):
        self.session_id = session_id
        self.participants = []

    def add_participant(self, player):
        self.participants.append(player)

    def assign_mvp(self):
        if len(self.participants) == 0:
            return

        max_score = self.participants[0].get_efficiency()
        for p in self.participants:
            if p.get_efficiency() > max_score:
                max_score = p.get_efficiency()

        for p in self.participants:
            if p.get_efficiency() == max_score:
                p.achievements.add("MVP")

    def generate_report(self, filepath):
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("--- Game Session Report ---\n")
            f.write("Session: " + self.session_id + "\n\n")

            for p in self.participants:
                f.write("Player: " + p.name + "\n")
                f.write("Status: Alive\n")

                if len(p.achievements) > 0:
                    ach_list = list(p.achievements)
                    ach_list.sort()
                    badges = ", ".join(ach_list)
                else:
                    badges = "None"

                f.write("Achievements: " + badges + "\n")
                f.write("Efficiency: " + str(p.get_efficiency()) + "\n")
                f.write("---------------------------\n")