from character import Character


class Warrior(Character):
    def check_basic_achievements(self):
        super().check_basic_achievements()

        attack_sum = 0
        for action in self.get_actions():
            if action > 0:
                attack_sum += action

        if attack_sum > 80:
            self.achievements.add("Rage Machine")