import os
import pygame as pg
import random
import sys
import time


WIDTH, HEIGHT = 1100, 650
DELTA = {
    pg.K_UP:(0, -5), 
    pg.K_DOWN:(0, +5), 
    pg.K_LEFT:(-5, 0), 
    pg.K_RIGHT:(+5, 0)
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def check_bound(rect: pg.rect) -> tuple[bool, bool]:
    yoko, tate = True, True
    if rect.left < 0 or WIDTH < rect.right:
        yoko = False
    if rect.top < 0 or HEIGHT < rect.bottom:
        tate = False

    return yoko, tate

def gameover(screen: pg.Surface) -> None:
    go_sc = pg.Surface((WIDTH, HEIGHT))  # 黒い短形を絵画するための空のSurfaceを作成
    go_sc.set_alpha(255)  # 透明度の設定
    go_txt = pg.font.Font(None, 80)  # フォントSurfaceの作成
    txt = go_txt.render("Game Over", True, (255, 255, 255))  # 文字の色等の設定
    go_sc.blit(txt, [(WIDTH / 2) - 150 , (HEIGHT / 2) - 20])  # Surfaceにbilt
    go_img = pg.image.load("fig/8.png")  # こうかとんSurfaceの作成
    go_sc.blit(go_img, [(WIDTH / 2) - 200, (HEIGHT / 2) - 25])  # 1個目をSurfaceにbilt
    go_sc.blit(go_img, [(WIDTH / 2) + 160, (HEIGHT / 2) - 25])  # 2個目をSurfaceにbilt
    screen.blit(go_sc, [0, 0])  # Surfaceをscreenにbilt
    pg.display.update() 
    time.sleep(5)


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bb_img = pg.Surface((20, 20))
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)
    bb_img.set_colorkey((0, 0, 0))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_rct = bb_img.get_rect()
    bb_rct.centerx = random.randint(0, 1099)
    bb_rct.centery = random.randint(0, 649)
    clock = pg.time.Clock()
    tmr = 0
    vx = +5
    vy = +5
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return

        if kk_rct.colliderect(bb_rct):
            gameover(screen)
            return
        
        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        for key, move in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += move[0]
                sum_mv[1] += move[1]
        kk_rct.move_ip(sum_mv)
        bb_rct.move_ip(vx, vy)
        if check_bound(kk_rct) != (True, True):
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])
        yoko, tate = check_bound(bb_rct)
        if not yoko:
            vx *= -1
        if not tate:
            vy *= -1
        screen.blit(kk_img, kk_rct)
        screen.blit(bb_img, bb_rct)
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
