import main_game as mg
import sys
mg.init()
sys.stdout = open('GAME_LOG.log', 'w', encoding='utf-8')
sys.stderr = sys.stdout
while True:
    flag=mg.event_calc()
    if flag:
        sys.exit()
        print("GAME OVER!")
