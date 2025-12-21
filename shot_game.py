import pyxel
import random
pyxel.init(200, 60, title="shooting")

enemies = [
    {"x": 190, "y":random.randint(10,50), "speed": -1, "score": 10, "alive": True},
]

player = {"x": 20, "y": pyxel.height - 25, "w": 15, "h": 20 ,"speed": 2}

pyxel.load("my_resource.pyxres")

HP = 200
bullet = 3
enemi_hunt = random.randint(10,20)

# 最大同時出現数（ここを変更して同時出現数を増減できます）
MAX_ENEMIES = 100

# rd_y の範囲を画面高さに合わせる
def rd_y():
    enemi_y = random.randint(10, pyxel.height - 10)
    return enemi_y

# 新しい敵を生成する関数
def spawn_enemy():
    return {
        "x": pyxel.width + 10,
        "y": rd_y(),
        "speed": -1 * random.randint(1, 2),
        "score": 10,
        "alive": True,
    }

def hit(x1,y1,w1,h1,x2,y2,w2,h2):
    if(x1 < x2 + w2 and x1 + w1 > x2 and
              y1 < y2 + h2 and y1 + h1 > y2):
        return True
    else:
        return False
def bullet_shot():
    global bullet
    bullet == 1
    
def ensure_enemies():
    while len(enemies) < MAX_ENEMIES:
        enemies.append(spawn_enemy())

# 起動時に数を揃える
ensure_enemies()

def update():
    global bullet,enemi_hunt,enemies, HP

    # プレイヤーの移動
    # 右移動
    if pyxel.btn(pyxel.KEY_DOWN):
        player["y"] += player["speed"]
    
    # 左移動
    if pyxel.btn(pyxel.KEY_UP):
        player["y"] -= player["speed"]
    
    if pyxel.btn(pyxel.KEY_UP):
        bullet_shot
    # リンゴの落下

    
    # 敵の移動・当たり判定（死亡した敵は spawn_list に追加）
    spawn_list = []
    for enemi in enemies:
        enemi["x"] += enemi["speed"]
        # もしもenemiが画面の左端を超えたら（左に移動する想定）
        if enemi["x"] < 10:
            enemi["alive"] = False
            spawn_list.append(spawn_enemy())
            HP -= 10
        # enemiとプレイヤーの衝突判定（プレイヤーの座標を使用）
        if hit(player["x"], player["y"], player["w"], player["h"], enemi["x"], enemi["y"], 13, 12):
            enemi["alive"] = False
            HP -= enemi["score"]
            enemi_hunt  += 1
            spawn_list.append(spawn_enemy())

    # 生きているenemi(alive = True)だけを集めて新しいリストを作る
    new_enemies = [] # 新しいリストを用意
    for enemi in enemies:
        if enemi["alive"]: # もしenemiが生きていたら
            new_enemies.append(enemi) # 新しいリストに追加

    # 死亡した分だけ新しい敵を追加して無限湧きにする
    new_enemies.extend(spawn_list)
    enemies = new_enemies

    # 指定数に満たない場合は補充して複数沸きを維持する
    ensure_enemies()

def draw_character(x,y,u,v,w,h):
    pyxel.blt( x , y , 1 , u , v , w , h , 11 )

def draw():
    pyxel.cls(6)
    for i in range(2):
        for enemi in enemies:
            if enemi["alive"]:
                draw_character(enemi["x"],enemi["y"],2,25,13,12)
            else:
                enemi["alive"] = True
                draw_character(enemi["x"],enemi["y"],2,25,13,12)
    
    draw_character(player["x"],player["y"],1,4,31,11) 
    if bullet == 3:
        draw_character(40,0,24,28,17,9) #弾(ショットガン)
    elif bullet == 2:
        draw_character(40,0,42,28,17,9)
    elif bullet == 1:
        draw_character(40,0,24,40,17,9)
    elif bullet == 0:
        draw_character(40,0,42,40,17,9)
    
    pyxel.rect(0,10,10,200,13) 
    pyxel.text(0, 0, f"HP: {HP}", 7)

pyxel.run(update, draw)