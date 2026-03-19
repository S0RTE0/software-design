from character import Character


class Shaman(Character):
    def check_basic_achievements(self):
        super().check_basic_achievements()

        zero_count = 0
        for action in self.get_actions():
            if action == 0:
                zero_count += 1

        if zero_count > 3:
            self.achievements.add("Support Pillar")