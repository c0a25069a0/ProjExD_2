import os
import pygame as pg
import random
import sys
import time


WIDTH, HEIGHT = 1100, 650
DELTA = {
    pg.K_UP:(0, -5),  # 上のキーが押されたときの動く値
    pg.K_DOWN:(0, +5),  # 下のキーが押されたときの動く値
    pg.K_LEFT:(-5, 0),  # 左のキーが押されたときの動く値
    pg.K_RIGHT:(+5, 0)  # 右のキーが押されたときの動く値
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def check_bound(rect: pg.rect) -> tuple[bool, bool]:
    yoko, tate = True, True  # 最初はどちらもTrueに設定、はみ出していたらFalseに変更
    if rect.left < 0 or WIDTH < rect.right:
        yoko = False
    if rect.top < 0 or HEIGHT < rect.bottom:
        tate = False

    return yoko, tate  # 横と縦ではみ出していないかのboolを返す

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

def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    bb_imgs = []  # 空のリストを作る
    for r in range(1, 11):
        bb_img = pg.Surface((20*r, 20*r))  # Surfaceを作成、rでだんだん大きくする
        bb_img.set_alpha(255)
        pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r)  # Surfaceに円を絵画
        bb_img.set_colorkey((0, 0, 0))
        bb_imgs.append(bb_img)  # リストにアペンド
    bb_accs = [a for a in range(1, 11)]  # 番号のリスト
    return bb_imgs, bb_accs

def get_kk_imgs() -> dict[tuple[int, int], pg.Surface]:
    kk_img0 = pg.image.load("fig/3.png")  # 左向きの元画像
    kk_img = pg.transform.flip(kk_img0, True, False)  # 左右反転した右向き画像
    kk_dict = {
        (0, 0): pg.transform.rotozoom(kk_img0, 0, 0.9),      # 静止（左向き）
        (-5, 0): pg.transform.rotozoom(kk_img0, 0, 0.9),     # 左
        (-5, -5): pg.transform.rotozoom(kk_img0, -45, 0.9),  # 左上
        (-5, +5): pg.transform.rotozoom(kk_img0, 45, 0.9),   # 左下
        (+5, 0): pg.transform.rotozoom(kk_img, 0, 0.9),      # 右
        (+5, -5): pg.transform.rotozoom(kk_img, 45, 0.9),    # 右上
        (+5, +5): pg.transform.rotozoom(kk_img, -45, 0.9),   # 右下
        (0, -5): pg.transform.rotozoom(kk_img, 90, 0.9),     # 上
        (0, +5): pg.transform.rotozoom(kk_img, -90, 0.9),    # 下
    }
    return kk_dict


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))  # スクリーンの設定
    bg_img = pg.image.load("fig/pg_bg.jpg")  # 背景をロード
    kk_imgs = get_kk_imgs()  # 方向ごとの画像辞書を取得
    kk_img = kk_imgs[(0, 0)]  # 最初は静止時の画像にしておく
    kk_rct = kk_img.get_rect()  # こうかとんのrectを取得
    kk_rct.center = 300, 20  # 中心を設定
    tmr = 0  # タイマー
    vx = +5  # 右方向に動くスピード・向き
    vy = +5  # 左方向に動くスピード・向き
    bb = init_bb_imgs()  # Surfaceのリストとレベルの数のリストを取得
    bb_imgs = bb[0]  # Surfaceのリスト
    bb_accs = bb[1]  # レベルの数のリスト
    bb_img = bb_imgs[0]  # 最初は0のSurfaceを設定
    bb_rct = bb_img.get_rect()  # 弾のrectを取得
    bb_rct.centerx = random.randint(0, 1099)  # 横の位置をランダムに
    bb_rct.centery = random.randint(0, 649)   # 縦の位置をランダムに
    clock = pg.time.Clock()
    

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return

        if kk_rct.colliderect(bb_rct):
            gameover(screen)
            return
        
        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        bb_img = bb_imgs[min(tmr//500, 9)]
        avx = vx * bb_accs[min(tmr//500, 9)]
        avy = vy * bb_accs[min(tmr//500, 9)]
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
        kk_img = kk_imgs[tuple(sum_mv)]
        kk_rct.move_ip(sum_mv)
        bb_rct.move_ip(avx, avy)
        bb_rct.width = bb_img.get_rect().width
        bb_rct.height = bb_img.get_rect().height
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
