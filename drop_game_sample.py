import pyxel
import random
pyxel.init(200, 60, title="shooting")

enemies = [
    {"x": 190, "y": 10, "speed": -1, "score": 10, "alive": True},
]

player = {"x": 20, "y": pyxel.height - 25, "w": 15, "h": 20 ,"speed": 2}

pyxel.load("my_resource.pyxres")

HP = 200
bullet = 3

# 当たり判定を調べる関数
def is_hit(player, enemi):
    if(player["x"] < enemi["x"] + 10 and
           player["x"] + player["w"] > enemi["x"] and
           player["y"] < enemi["y"] + 10 and
           player["y"] + player["h"] > enemi["y"]):
        return True
    else:
        return False

def rd_y():
    enemi_y = random.randint(10,150)
    return enemi_y

def hit(x1,y1,w1,h1,x2,y2,w2,h2):
    if(x1 < x2 + w2 and x1 + w1 > x2 and
              y1 < y2 + h2 and y1 + h1 > y2):
        return True
    else:
        return False

def update():
    global apples, HP

    # プレイヤーの移動
    # 右移動
    if pyxel.btn(pyxel.KEY_DOWN):
        player["y"] += player["speed"]
    
    # 左移動
    if pyxel.btn(pyxel.KEY_UP):
        player["y"] -= player["speed"]

    # リンゴの落下
    for enemi in enemies:
        enemi["x"] += enemi["speed"]

        # もしリンゴが画面の下端を超えたら
        if enemi["x"] < pyxel.width:
            # 生存フラグをFalseにする
            enemi["alive"] = False
        
        # リンゴとプレイヤーの衝突判定
        if(hit(1,10,10,200,enemi["x"],enemi["y"],13,12)):
            
            # 当たった場合の処理
            enemi["alive"] = False
            HP -= enemi["score"]



    # 生きているリンゴ(alive = True)だけを集めて新しいリストを作る
    new_enemies = [] # 新しいリストを用意
    for enemi in enemies:
        if enemi["alive"]: # もしリンゴが生きていたら
            new_enemies.append(enemi) # 新しいリストに追加
    
    # 元のリストを新しいリストで上書き
    apples = new_enemies

def draw_character(x,y,u,v,w,h):
    pyxel.blt( x , y , 1 , u , v , w , h , 11 )

def draw():
    pyxel.cls(6)
#    for apple in apples:
#        if apple["alive"]:
#            pyxel.rect(apple["x"], apple["y"], 10, 10, 8)
#        else:
#            apple["y"] = 10
#            apple["alive"] = True
#            pyxel.rect(apple["x"], apple["y"], 10, 10, 8)
#    
    draw_character(player["x"],player["y"],1,4,31,11)
    draw_character(40,0,24,28,17,9) #player
    for enemi in enemies:

        draw_character(enemi["x"],enemi["y"],2,25,13,12)


    pyxel.rect(0,10,10,200,13) 
    pyxel.text(0, 0, f"HP: {HP}", 7)

pyxel.run(update, draw)