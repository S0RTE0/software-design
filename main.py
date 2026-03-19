from warrior import Warrior
from mage import Mage
from shaman import Shaman
from game_session import GameSession

p1 = Warrior("Dimp", [25, -10, 0, 40, -5])
p2 = Mage("Vovp", [35, 0, -20, 50])
p3 = Shaman("Adrianp", [0, -5, 15, 0, 10, 0, 0, 0])

game = GameSession("Session_001")
game.add_participant(p1)
game.add_participant(p2)
game.add_participant(p3)

for player in game.participants:
    player.check_basic_achievements()

game.assign_mvp()

game.generate_report("report.txt")
print("Report has been generated")