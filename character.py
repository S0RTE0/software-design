class Character:
    def __init__(self, name, actions):
        self.name = name
        self.__actions = []
        for action in actions:
            self.__actions.append(action)

        self.achievements = set()

    def add_action(self, action_value):
        self.__actions.append(action_value)

    def get_actions(self):
        return self.__actions

    def get_efficiency(self):
        total = 0
        for action in self.__actions:
            total += action
        return total

    def check_basic_achievements(self):
        taken_damage = 0
        for action in self.__actions:
            if action < 0:
                taken_damage += (action * -1)

        if taken_damage > 20:
            self.achievements.add("Tank")
        if taken_damage == 0:
            self.achievements.add("Lucky")