@namespace
class SpriteKind:
    Sheild = SpriteKind.create()
    Sword = SpriteKind.create()
    Boss = SpriteKind.create()
    Bomb = SpriteKind.create()
    Zelda = SpriteKind.create()
    finalB = SpriteKind.create()

def on_overlap_tile(sprite25, location20):
    tiles.place_on_random_tile(Link, assets.tile("""
        myTile10
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile46
        """),
    on_overlap_tile)

def on_overlap_tile2(sprite21, location16):
    global _1, _2, _3
    tiles.set_current_tilemap(tilemap("""
        level17
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
    _1 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile18
        """))
    _1 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile18
        """))
    _1 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile18
        """))
    _1 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile18
        """))
    _1 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile18
        """))
    _1 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile18
        """))
    _1 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff1111ff........
            .......fb111111bf.......
            .......f11111111f.......
            ......fd11111111df......
            ......fd11111111df......
            ......fddd1111dddf......
            ......fbdbfddfbdbf......
            ......fcdcf11fcdcf......
            .......fb111111bf.......
            ......fffcdb1bdffff.....
            ....fc111cbfbfc111cf....
            ....f1b1b1ffff1b1b1f....
            ....fbfbffffffbfbfbf....
            .........ffffff.........
            ...........fff..........
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile18
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile18
        """))
scene.on_overlap_tile(SpriteKind.Bomb,
    assets.tile("""
        myTile1
        """),
    on_overlap_tile2)

def on_overlap_tile3(sprite15, location10):
    game.show_long_text("I can take you anywhere for a price", DialogLayout.BOTTOM)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile28
        """),
    on_overlap_tile3)

def on_overlap_tile4(sprite17, location12):
    global bombBlock
    tiles.set_current_tilemap(tilemap("""
        level1
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
    bombBlock = 1
    game.show_long_text("Bomb", DialogLayout.BOTTOM)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile23
        """),
    on_overlap_tile4)

def on_overlap_tile5(sprite5, location3):
    tiles.set_current_tilemap(tilemap("""
        level9
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.stair_large)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile20
        """),
    on_overlap_tile5)

def on_on_overlap(sprite8, otherSprite3):
    otherSprite3.destroy(effects.spray, 500)
    sprite8.destroy(effects.fountain, 500)
    info.player4.change_score_by(100)
sprites.on_overlap(SpriteKind.Bomb, SpriteKind.enemy, on_on_overlap)

def on_b_pressed():
    global Bomb2, Bb
    if bombBlock == 0:
        if MasterSword == 1:
            Link.set_image(img("""
                . . . . . 7 7 7 7 7 7 . . . . .
                . . . . 7 7 7 7 7 7 7 7 . . . .
                . . 4 . 7 e e e e e e 7 . 4 . .
                . . 4 . e e e e e e e e . 4 . .
                . . 4 4 e 4 7 4 4 7 4 e 4 4 . .
                . . 4 4 e 4 e 4 4 e 4 e 4 4 . .
                . . . 4 4 4 4 4 4 4 4 4 4 e . .
                . . . 7 7 4 4 e e 4 4 7 7 e . .
                . e e e e e 4 4 4 4 7 7 e e e .
                e e 2 e e e e 7 7 7 7 7 4 e e .
                e 2 2 2 e e 2 e e 7 7 4 4 4 e .
                e e 2 e e e 2 7 e e e e 4 4 4 .
                e e 2 e e e 2 e e 7 7 7 7 4 . .
                e e e e e e 2 7 7 7 7 7 . . . .
                . 2 2 2 2 2 e . . e e e . . . .
                . . . . e e e . . . . . . . . .
                """))
            Link.set_kind(SpriteKind.Sheild)
        else:
            Link.set_image(img("""
                . . . . . 7 7 7 7 7 7 . . . . .
                . . . . 7 7 7 7 7 7 7 7 . . . .
                . . 4 . 7 e e e e e e 7 . 4 . .
                . . 4 . e e e e e e e e . 4 . .
                . . 4 4 e 4 7 4 4 7 4 e 4 4 . .
                . . 4 4 e 4 e 4 4 e 4 e 4 4 . .
                . . . 4 4 4 4 4 4 4 4 4 4 e . .
                . . . 7 7 4 4 e e 4 4 7 7 e . .
                . e e e e e 4 4 4 4 7 7 e e e .
                e e e e e e e 7 7 7 7 7 4 e e .
                e e e e e e 2 e e 7 7 4 4 4 e .
                e e e e e e 2 7 e e e e 4 4 4 .
                e e e e e e 2 e e 7 7 7 7 4 . .
                e e e e e e 2 7 7 7 7 7 . . . .
                . 2 2 2 2 2 e . . e e e . . . .
                . . . . e e e . . . . . . . . .
                """))
            Link.set_kind(SpriteKind.Sheild)
    elif bombBlock == 1:
        Bomb2 = sprites.create_projectile_from_sprite(img("""
                . . . . . . . 5 5 5 . . . . . .
                . . . . . 8 8 8 8 8 8 8 . . . .
                . . . 8 8 9 9 9 8 9 9 9 8 8 . .
                . . 8 8 9 9 9 9 8 9 9 9 9 8 8 .
                . . 8 9 8 9 9 9 8 9 9 9 8 9 8 .
                . 8 9 9 9 8 9 9 8 9 9 8 9 9 9 8
                . 8 9 9 9 9 8 9 8 9 8 9 9 9 9 8
                . 8 9 9 9 9 9 8 8 8 9 9 9 9 9 8
                . 8 8 8 8 8 8 8 9 8 8 8 8 8 8 8
                . 8 9 9 9 9 9 8 8 8 9 9 9 9 9 8
                . 8 9 9 9 9 8 9 8 9 8 9 9 9 9 8
                . 8 9 9 9 8 9 9 8 9 9 8 9 9 9 8
                . . 8 9 8 9 9 9 8 9 9 9 8 9 8 .
                . . 8 8 9 9 9 9 8 9 9 9 9 8 8 .
                . . . 8 8 9 9 9 8 9 9 9 8 8 . .
                . . . . . 8 8 8 8 8 8 8 . . . .
                """),
            Link,
            0,
            0)
        Bomb2.set_kind(SpriteKind.Bomb)
    elif bombBlock == 2:
        _1.follow(_2)
        _2.follow(_3)
        _3.follow(_1)
        dBoss.follow(_1)
        pause(2000)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        dBoss.follow(Link)
    elif bombBlock == 3:
        Link.set_kind(SpriteKind.Bomb)
        pause(2000)
        Link.set_kind(SpriteKind.player)
    Bb = 1
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_on_overlap2(sprite13, otherSprite5):
    global bDead
    if Attack == 1:
        pause(2000)
        otherSprite5.destroy(effects.spray, 500)
        info.player4.change_score_by(500)
        bDead = bDead + 1
    else:
        info.change_life_by(-3)
        pause(2000)
    if bDead == 5:
        otherSprite5.destroy()
        info.change_life_by(3)
sprites.on_overlap(SpriteKind.player, SpriteKind.Boss, on_on_overlap2)

def on_overlap_tile6(sprite22, location17):
    if info.player4.score() > 99:
        tiles.place_on_random_tile(Link, assets.tile("""
            myTile9
            """))
        info.player4.change_score_by(-200)
        info.change_life_by(-0.5)
    else:
        game.set_dialog_cursor(img("""
            ........................
            ..........bbbb..........
            ........bbddddbb........
            .......bddbbbbddb.......
            ......bdbbddddbbdb......
            .....bdbbdbbbbdbbdb.....
            .....bdbdbddddbdbdb.....
            .....cdbbdbbbbdbbdc.....
            .....cbdbbddddbbdbc.....
            .....efbddbbbbddbce.....
            .....eeffbddddbccee.....
            .....eeeeffcccceee......
            .....ceeeeeeeeeeee......
            .....ceeeeeeeeeeee......
            .....feeeeeeeeeeee......
            .....cceeeeeeeeeee......
            ......feeeeeeeeeee......
            .....6fceeeeeeeeee6.....
            ....6776eeeeeeeee676....
            ...6777666eeee6666776...
            ..67768.67766777667776..
            ...668..7768867788666...
            ........77....77........
            ........6......6........
            """))
        game.set_dialog_frame(img("""
            8888.....88....888....88.88....888....888...8888
            867788..8768..86768..8678768..86768..8678.887768
            8767768.8777886767688777877788676768877788677678
            877677686767787767787767676778776778776786776778
            .8778766677678776778767767767877677876778678778.
            .8677866867668676768667686766867676866766687768.
            ..86668688676886868867688867688686886768686668..
            .888666888888888888888888888888888888888866688..
            87777688666666666666666666666666666666668886688.
            867677686666666666666666666666666666666688677778
            .87766786666666666666666666666666666666686776768
            ..877668666666666666666666666666666666668766778.
            ..88888866666666666666666666666666666666866778..
            .867768866666666666666666666666666666666888888..
            86777768666666666666666666666666666666668867768.
            876666886666666666666666666666666666666686777768
            867777686666666666666666666666666666666688666678
            .86776886666666666666666666666666666666686777768
            ..888888666666666666666666666666666666668867768.
            ..87768866666666666666666666666666666666888888..
            .877667866666666666666666666666666666666866778..
            86767768666666666666666666666666666666668766778.
            877776886666666666666666666666666666666686776768
            .88668886666666666666666666666666666666688677778
            87777688666666666666666666666666666666668886688.
            867677686666666666666666666666666666666688677778
            .87766786666666666666666666666666666666686776768
            ..877668666666666666666666666666666666668766778.
            ..88888866666666666666666666666666666666866778..
            .867768866666666666666666666666666666666888888..
            86777768666666666666666666666666666666668867768.
            876666886666666666666666666666666666666686777768
            867777686666666666666666666666666666666688666678
            .86776886666666666666666666666666666666686777768
            ..888888666666666666666666666666666666668867768.
            ..87766866666666666666666666666666666666888888..
            .877667866666666666666666666666666666666866778..
            86767768666666666666666666666666666666668766778.
            877776886666666666666666666666666666666686776768
            .88668886666666666666666666666666666666688677778
            ..886668888888888888888888888888888888888666888.
            ..86668686768868688676888676886868867688686668..
            .8677866676686767686676867668676768667686687768.
            .8778768776787767787677677678776778767766678778.
            877677687677877677877676767787767787767686776778
            8767768877788676768877787778867676887778.8677678
            867788.8768..86768..8678768..86768..8678..887768
            8888...888....888....88.88....888....88.....8888
            """))
        game.show_long_text("Your broke sorry", DialogLayout.BOTTOM)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile6
        """),
    on_overlap_tile6)

def on_on_overlap3(sprite4, otherSprite2):
    global heartPlus
    otherSprite2.destroy(effects.spray, 500)
    sprite4.destroy(effects.fountain, 500)
    info.player4.change_score_by(100)
    heartPlus = heartPlus + 10
sprites.on_overlap(SpriteKind.Bomb, SpriteKind.Boss, on_on_overlap3)

def on_overlap_tile7(sprite3, location2):
    tiles.set_current_tilemap(tilemap("""
        level5
        """))
    tiles.place_on_random_tile(Link, assets.tile("""
        myTile37
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile35
        """),
    on_overlap_tile7)

def spawnEnemy3():
    global _1, _2, _3
    _1 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile10
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile44
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile29
        """))

def on_overlap_tile8(sprite16, location11):
    tiles.place_on_random_tile(Link, assets.tile("""
        myTile44
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile45
        """),
    on_overlap_tile8)

def on_a_pressed():
    global Attack, Lm, Rm, Um, Dm, Ln, Rn, Un, Dn
    if MasterSword == 1:
        Link.set_image(img("""
            . . . . . . . . . . . . . . . .
            . . . . . 7 7 7 7 . . . . . . .
            . . . 7 7 7 7 7 e e e e . . . .
            . 7 7 7 4 7 7 e e e e e e . . .
            7 7 7 7 4 4 e e e e e e . . . .
            7 . 7 7 4 4 4 e 4 4 7 4 . . . .
            . . 7 e e 4 4 e 4 4 e 4 4 . . .
            . . . e e e 4 4 4 4 4 4 . . . .
            . . . . 7 7 7 7 4 4 4 4 . . . .
            . . . e e 7 7 4 4 4 e e 4 8 8 .
            . . e e e e e 4 4 4 7 e 4 1 1 8
            . 7 e e e e e 4 4 7 7 e . 8 8 .
            . 7 7 e e e e 7 7 7 e . . . . .
            e e 7 7 7 7 7 e e e e 7 . . . .
            e e e 7 7 7 7 7 7 7 7 e e . . .
            . e e e . . . . . e e e . . . .
            """))
        Attack = 1
        if controller.left.is_pressed():
            Lm = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . 9 . . . . 9 . . .
                    . . . . . . . . . . . . . . . .
                    . . . . 9 . . . 9 . . . . 9 . .
                    . . . . . . . . . . . . . . . .
                    . 9 . . . . 9 . . . . . . . . .
                    . . . . . . . . . . . . 8 8 . .
                    . . . 8 8 8 8 8 8 8 8 8 8 8 . .
                    . . 8 1 1 1 1 1 1 1 1 1 8 8 8 8
                    . 9 8 1 1 1 1 1 1 1 1 1 8 8 8 8
                    . . . 8 8 8 8 8 8 8 8 8 8 8 . .
                    . . . . . . . . . . . . 8 8 . .
                    . . . 9 . . . . . . . . . . 9 .
                    . . . . . . . 9 . . . . . . . .
                    9 . . . . . . . . 9 . . . 9 . .
                    . . . 9 . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                Link,
                -50,
                0)
        elif controller.right.is_pressed():
            Rm = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . 9 . . .
                    . . 9 . . . 9 . . . . . . . . 9
                    . . . . . . . . 9 . . . . . . .
                    . 9 . . . . . . . . . . 9 . . .
                    . . 8 8 . . . . . . . . . . . .
                    . . 8 8 8 8 8 8 8 8 8 8 8 . . .
                    8 8 8 8 1 1 1 1 1 1 1 1 1 8 9 .
                    8 8 8 8 1 1 1 1 1 1 1 1 1 8 . .
                    . . 8 8 8 8 8 8 8 8 8 8 8 . . .
                    . . 8 8 . . . . . . . . . . . .
                    . . . . . . . . . 9 . . . . 9 .
                    . . . . . . . . . . . . . . . .
                    . . 9 . . . . 9 . . . 9 . . . .
                    . . . . . . . . . . . . . . . .
                    . . . 9 . . . . 9 . . . . . . .
                    """),
                Link,
                50,
                0)
        elif controller.up.is_pressed():
            Um = sprites.create_projectile_from_sprite(img("""
                    . . 9 . . . . . . . . . . . . .
                    . . . . . . . 9 . . . 9 . . . .
                    . . . . . . . 8 8 . . . . . . .
                    . 9 . . 9 . 8 1 1 8 . . . . . .
                    . . . . . . 8 1 1 8 . . . 9 . .
                    . . . . . . 8 1 1 8 . . . . . .
                    . . . . . . 8 1 1 8 . 9 . . . .
                    . . . 9 . . 8 1 1 8 . . . . . 9
                    . . . . . . 8 1 1 8 . . . 9 . .
                    . . 9 . . . 8 1 1 8 . . . . . .
                    . . . . . . 8 1 1 8 . . . . . .
                    . . . . . . 8 1 1 8 . . . . . .
                    . . . . . 8 8 8 8 8 8 . . . . 9
                    . . 9 . . 8 8 8 8 8 8 . . 9 . .
                    . . . . 9 . . 8 8 . . . . . . .
                    . . . . . . . 8 8 . . . . . . .
                    """),
                Link,
                0,
                -50)
        elif controller.down.is_pressed():
            Dm = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . 8 8 . . . . . . .
                    . . . . . . . 8 8 . . 9 . . . .
                    . . 9 . . 8 8 8 8 8 8 . . 9 . .
                    9 . . . . 8 8 8 8 8 8 . . . . .
                    . . . . . . 8 1 1 8 . . . . . .
                    . . . . . . 8 1 1 8 . . . . . .
                    . . . . . . 8 1 1 8 . . . 9 . .
                    . . 9 . . . 8 1 1 8 . . . . . .
                    9 . . . . . 8 1 1 8 . . 9 . . .
                    . . . . 9 . 8 1 1 8 . . . . . .
                    . . . . . . 8 1 1 8 . . . . . .
                    . . 9 . . . 8 1 1 8 . . . . . .
                    . . . . . . 8 1 1 8 . 9 . . 9 .
                    . . . . . . . 8 8 . . . . . . .
                    . . . . 9 . . . 9 . . . . . . .
                    . . . . . . . . . . . . . 9 . .
                    """),
                Link,
                0,
                50)
    else:
        Link.set_image(img("""
            . . . . . . . . . . . . . . . .
            . . . . . 7 7 7 7 . . . . . . .
            . . . 7 7 7 7 7 e e e e . . . .
            . 7 7 7 4 7 7 e e e e e e . . .
            7 7 7 7 4 4 e e e e e e . . . .
            7 . 7 7 4 4 4 e 4 4 7 4 . . . .
            . . 7 e e 4 4 e 4 4 e 4 4 . . .
            . . . e e e 4 4 4 4 4 4 . . . .
            . . . . 7 7 7 7 4 4 4 4 . e e .
            . . . e e 7 7 4 4 4 e e 4 2 2 e
            . . e e e e e 4 4 4 7 e 4 e e .
            . 7 e e e e e 4 4 7 7 e . . . .
            . 7 7 e e e e 7 7 7 e . . . . .
            e e 7 7 7 7 7 e e e e 7 . . . .
            e e e 7 7 7 7 7 7 7 7 e e . . .
            . e e e . . . . . e e e . . . .
            """))
        Attack = 1
        if controller.left.is_pressed():
            Ln = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . e e . .
                    . . . e e e e e e e e e e e . .
                    . . e 2 2 2 2 2 2 2 2 2 e e e e
                    . . e 2 2 2 2 2 2 2 2 2 e e e e
                    . . . e e e e e e e e e e e . .
                    . . . . . . . . . . . . e e . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                Link,
                -50,
                0)
        elif controller.right.is_pressed():
            Rn = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . e e . . . . . . . . . . . .
                    . . e e e e e e e e e e e . . .
                    e e e e 2 2 2 2 2 2 2 2 2 e . .
                    e e e e 2 2 2 2 2 2 2 2 2 e . .
                    . . e e e e e e e e e e e . . .
                    . . e e . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                Link,
                50,
                0)
        elif controller.up.is_pressed():
            Un = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . e e . . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . e e e e e e . . . . .
                    . . . . . e e e e e e . . . . .
                    . . . . . . . e e . . . . . . .
                    . . . . . . . e e . . . . . . .
                    """),
                Link,
                0,
                -50)
        elif controller.down.is_pressed():
            Dn = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . e e . . . . . . .
                    . . . . . . . e e . . . . . . .
                    . . . . . e e e e e e . . . . .
                    . . . . . e e e e e e . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . e 2 2 e . . . . . .
                    . . . . . . . e e . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                Link,
                0,
                50)
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def dungeonRaid():
    tiles.set_current_tilemap(tilemap("""
        level4
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
    dBoss2()
    dEnemy()

def on_on_overlap4(sprite26, otherSprite6):
    global fBoss, Prin
    if MasterSword > 0:
        fBoss = fBoss + 1
        sprite26.destroy()
    if bDead == 10:
        otherSprite6.destroy()
        tiles.set_current_tilemap(tilemap("""
            level18
            """))
        Prin = sprites.create(img("""
                . . . . . e e e e e e . . . . .
                . . . . 2 e e 2 2 e e 2 . . . .
                . . . . 2 e e e e e e 2 . . . .
                . . . e e e f 2 2 f e e e . . .
                . . . e e 2 f 2 2 f 2 e e . . .
                . . . e e 2 2 2 2 2 2 e e . . .
                . . . e e e 2 e e 2 e e e . . .
                . . . e e 4 4 2 2 4 4 e e . . .
                . . e e 2 4 4 4 4 4 4 2 e e . .
                . . e e 2 2 4 4 4 4 2 2 e e . .
                . . e e 2 4 e 2 2 e 4 2 e e . .
                . . 2 2 4 4 4 4 4 4 4 4 2 2 . .
                . . e e 4 4 4 4 4 4 4 4 e e . .
                . . e 4 4 4 4 4 4 4 4 4 4 e . .
                . . e 4 4 4 4 4 4 4 4 4 4 e . .
                . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 .
                """),
            SpriteKind.Zelda)
        tiles.place_on_random_tile(Prin, assets.tile("""
            myTile
            """))
sprites.on_overlap(SpriteKind.projectile, SpriteKind.finalB, on_on_overlap4)

def on_overlap_tile9(sprite18, location13):
    global bombBlock
    if bombBlock == 0:
        bombBlock = 1
        game.show_long_text("Bomb", DialogLayout.BOTTOM)
    elif bombBlock == 1:
        bombBlock = 0
        game.show_long_text("Shild", DialogLayout.BOTTOM)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile21
        """),
    on_overlap_tile9)

def on_overlap_tile10(sprite23, location18):
    global bombBlock
    tiles.set_current_tilemap(tilemap("""
        level1
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
    bombBlock = 2
    game.show_long_text("No enemy attack ", DialogLayout.BOTTOM)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile24
        """),
    on_overlap_tile10)

def on_overlap_tile11(sprite2, location):
    tiles.set_current_tilemap(tilemap("""
        level1
        """))
    tiles.place_on_random_tile(Link, assets.tile("""
        myTile31
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile43
        """),
    on_overlap_tile11)

def on_overlap_tile12(sprite20, location15):
    global MasterSword
    if info.life() > 9:
        Link.set_image(img("""
            . . . . . 7 7 7 7 7 7 . . . . .
            . . . . 7 7 7 7 7 7 7 7 . . . .
            . . 4 . 7 e e e e e e 7 . 4 . .
            . . 4 . e e e e e e e e . 4 . .
            . . 4 4 e 4 7 4 4 7 4 e 4 4 . .
            . . 4 4 e 4 e 4 4 e 4 e 4 4 . .
            . . e 4 4 4 4 4 4 4 4 4 4 e . .
            . . e e 7 4 4 e e 4 4 7 7 e . .
            . . 4 7 7 7 4 4 4 4 7 7 . . . .
            . . 4 7 7 7 7 7 7 7 7 7 4 . . .
            . . . e 7 7 e e e 7 7 4 4 4 . .
            . . . 7 e e e 7 e e e e 4 4 4 .
            . . . 7 7 7 e e e 7 7 7 7 4 . .
            . . . . e 7 7 7 7 7 7 7 . . . .
            . . . . e e e . . e e e . . . .
            . . . . e e e . . . . . . . . .
            """))
        MasterSword = 1
        tiles.set_current_tilemap(tilemap("""
            level1
            """))
        tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
    else:
        linkDeath()
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile5
        """),
    on_overlap_tile12)

def spawnEnemy2():
    global _1, _2, _3
    _1 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile10
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile44
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile29
        """))
def dEnemy():
    global _1, _2, _3
    if dungeon == 0:
        _1 = sprites.create(img("""
                . . . . 8 . 8 . . 8 . 8 . . . .
                . . . 8 8 . b 8 8 b . 8 8 . . .
                . . 8 8 8 8 b 8 8 b 8 8 8 8 . .
                . . 8 8 8 8 8 8 8 8 8 8 8 8 . .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                8 8 . 8 . 8 8 8 8 8 8 . 8 . 8 8
                8 . . . . . 8 . . 8 . . . . . 8
                """),
            SpriteKind.enemy)
        _2 = sprites.create(img("""
                . . . . 8 . 8 . . 8 . 8 . . . .
                . . . 8 8 . b 8 8 b . 8 8 . . .
                . . 8 8 8 8 b 8 8 b 8 8 8 8 . .
                . . 8 8 8 8 8 8 8 8 8 8 8 8 . .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                8 8 . 8 . 8 8 8 8 8 8 . 8 . 8 8
                8 . . . . . 8 . . 8 . . . . . 8
                """),
            SpriteKind.enemy)
        _3 = sprites.create(img("""
                . . . . 8 . 8 . . 8 . 8 . . . .
                . . . 8 8 . b 8 8 b . 8 8 . . .
                . . 8 8 8 8 b 8 8 b 8 8 8 8 . .
                . . 8 8 8 8 8 8 8 8 8 8 8 8 . .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                8 8 . 8 . 8 8 8 8 8 8 . 8 . 8 8
                8 . . . . . 8 . . 8 . . . . . 8
                """),
            SpriteKind.enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.place_on_random_tile(_1, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_2, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_3, sprites.dungeon.dark_ground_center)
    elif dungeon == 1:
        _1 = sprites.create(img("""
                . . . . . . b 1 b 1 . . . 1 1 1
                b b . . . b 8 8 8 b b . . b b b
                1 1 1 . b 8 1 8 1 8 1 . 1 1 1 1
                b b b . b 8 8 8 8 8 b 1 b b b .
                . 1 1 1 1 b b b b b 1 1 1 1 . .
                . . b b b 1 1 1 1 1 b b b . . .
                . . . 1 1 b b b b b 1 1 . . . .
                . . . b b 1 1 1 1 1 b b . . . .
                . . . 1 1 b b b b b 1 1 . . . .
                . . . b b b 1 1 1 1 b b . . . .
                . . . 1 1 1 b b b b b 1 1 . . .
                . . . b b b b 1 1 1 1 1 b . . .
                . . . 1 1 1 1 . . b b b 1 1 1 .
                . . . b b b . . . . . 1 b b b .
                . 1 1 1 1 1 . . . . . . . . . .
                . b b b b b . . . . . . . . . .
                """),
            SpriteKind.enemy)
        _2 = sprites.create(img("""
                . . . . . . b 1 b 1 . . . . 1 1
                b b . . . b 8 8 8 b b . . b b b
                1 1 . . b 8 1 8 1 8 1 . 1 1 1 1
                b b b . b 8 8 8 8 8 b . b b b .
                . 1 1 1 1 b b b b b 1 1 1 1 . .
                . . b b b 1 1 1 1 1 b b b . . .
                . . 1 1 1 b b b b b 1 1 . . . .
                . . . b b 1 1 1 1 1 b b . . . .
                . . . 1 1 b b b b b 1 1 . . . .
                . . . b b b 1 1 1 1 b b . . . .
                . . . 1 1 1 b b b b b 1 1 . . .
                . . . b b b b 1 1 1 1 1 b . . .
                . . . 1 1 1 1 . . b b b 1 1 1 .
                . . . b b b . . . . . 1 b b b .
                . 1 1 1 1 1 . . . . . . . . . .
                . b b b b b . . . . . . . . . .
                """),
            SpriteKind.enemy)
        _3 = sprites.create(img("""
                . . . . . . b 1 b 1 . . . . 1 1
                b b . . . b 8 8 8 b b . . b b b
                1 1 . . b 8 1 8 1 8 1 . 1 1 1 1
                b b b . b 8 8 8 8 8 b 1 b b b .
                . 1 1 1 b b b b b b 1 1 1 1 . .
                . b b b 1 1 1 1 1 1 b b b . . .
                . . 1 1 b b b b b b 1 1 . . . .
                . . b b 1 1 1 1 1 1 b b . . . .
                . . 1 1 b b b b b b 1 1 . . . .
                . . b b b 1 1 1 1 1 b b . . . .
                . . 1 1 1 b b b b b b 1 1 . . .
                . . b b b b 1 1 1 1 1 1 b . . .
                . . 1 1 1 1 . . . b b b 1 1 1 .
                . . b b b . . . . . . 1 b b b .
                . 1 1 1 1 . . . . . . . . . . .
                . b b b b . . . . . . . . . . .
                """),
            SpriteKind.enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.place_on_random_tile(_1, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_2, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_3, sprites.dungeon.dark_ground_center)
    elif dungeon == 2:
        _1 = sprites.create(img("""
                . 1 1 1 . . . . . . 1 1 1 .
                1 1 1 1 1 . 4 4 . 1 1 1 1 1
                . 1 1 1 1 1 4 4 1 1 1 1 1 .
                . . . . 2 1 4 4 1 2 . . . .
                . . . 2 1 1 2 2 1 1 2 . . .
                . . 1 1 1 1 2 2 1 1 1 1 . .
                . 1 1 1 1 2 2 2 2 1 1 1 1 .
                . 1 1 1 1 2 2 2 2 1 1 1 1 .
                1 1 1 1 2 2 2 2 2 2 1 1 1 1
                . . 4 2 2 2 2 2 2 2 2 4 . .
                . 4 4 2 2 2 2 2 2 2 2 4 4 .
                . . . 4 2 2 2 2 2 2 4 . . .
                . . . 4 4 . 4 4 . 4 4 . . .
                . . . . . . 4 4 . . . . . .
                """),
            SpriteKind.enemy)
        _2 = sprites.create(img("""
                . 1 1 1 . . . . . . 1 1 1 .
                1 1 1 1 1 . 4 4 . 1 1 1 1 1
                . 1 1 1 1 1 4 4 1 1 1 1 1 .
                . . . . 2 1 4 4 1 2 . . . .
                . . . 2 1 1 2 2 1 1 2 . . .
                . . 1 1 1 1 2 2 1 1 1 1 . .
                . 1 1 1 1 2 2 2 2 1 1 1 1 .
                . 1 1 1 1 2 2 2 2 1 1 1 1 .
                1 1 1 1 2 2 2 2 2 2 1 1 1 1
                . . 4 2 2 2 2 2 2 2 2 4 . .
                . 4 4 2 2 2 2 2 2 2 2 4 4 .
                . . . 4 2 2 2 2 2 2 4 . . .
                . . . 4 4 . 4 4 . 4 4 . . .
                . . . . . . 4 4 . . . . . .
                """),
            SpriteKind.enemy)
        _3 = sprites.create(img("""
                . 1 1 1 . . . . . . 1 1 1 .
                1 1 1 1 1 . 4 4 . 1 1 1 1 1
                . 1 1 1 1 1 4 4 1 1 1 1 1 .
                . . . . 2 1 4 4 1 2 . . . .
                . . . 2 1 1 2 2 1 1 2 . . .
                . . 1 1 1 1 2 2 1 1 1 1 . .
                . 1 1 1 1 2 2 2 2 1 1 1 1 .
                . 1 1 1 1 2 2 2 2 1 1 1 1 .
                1 1 1 1 2 2 2 2 2 2 1 1 1 1
                . . 4 2 2 2 2 2 2 2 2 4 . .
                . 4 4 2 2 2 2 2 2 2 2 4 4 .
                . . . 4 2 2 2 2 2 2 4 . . .
                . . . 4 4 . 4 4 . 4 4 . . .
                . . . . . . 4 4 . . . . . .
                """),
            SpriteKind.enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.place_on_random_tile(_1, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_2, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_3, sprites.dungeon.dark_ground_center)
    elif dungeon == 3:
        _1 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . 6 . . . . . . . .
                . . . . . . 6 6 9 . . . . . . .
                . . . . . . 6 6 9 . . . . . . .
                . . . . . 6 6 6 6 9 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . . 6 6 6 6 . . . . . .
                """),
            SpriteKind.enemy)
        _2 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . 6 . . . . . . . .
                . . . . . . 6 6 9 . . . . . . .
                . . . . . . 6 6 9 . . . . . . .
                . . . . . 6 6 6 6 9 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . . 6 6 6 6 . . . . . .
                """),
            SpriteKind.enemy)
        _3 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . 6 . . . . . . . .
                . . . . . . 6 6 9 . . . . . . .
                . . . . . . 6 6 9 . . . . . . .
                . . . . . 6 6 6 6 9 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . 6 6 6 6 6 6 . . . . .
                . . . . . . 6 6 6 6 . . . . . .
                """),
            SpriteKind.enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.place_on_random_tile(_1, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_2, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_3, sprites.dungeon.dark_ground_center)
    elif dungeon == 4:
        _1 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . 6 6 6 6 6 6 . . . . . .
                . . 6 6 6 6 6 6 6 6 6 . . . . .
                . 6 6 6 6 6 6 6 6 6 6 6 . . . .
                . . 6 6 6 6 8 8 8 8 6 6 . 6 . .
                . . 8 6 6 8 8 1 8 1 8 6 6 6 8 .
                6 . 8 8 6 8 8 1 8 1 8 6 6 6 8 .
                . 6 8 6 6 6 6 6 6 6 6 6 6 6 . .
                . 6 8 6 6 6 6 6 6 6 6 6 6 6 . .
                . 6 8 6 6 6 6 6 1 6 6 6 6 6 . .
                . . 6 6 6 6 6 1 8 1 6 6 6 . . .
                . . 6 6 8 6 6 6 1 6 6 6 6 . . .
                . . 6 6 8 6 6 6 6 6 6 6 6 . . .
                . . . 6 8 6 6 6 6 6 6 6 6 6 . .
                . . . 8 6 6 6 6 6 6 6 6 6 6 . .
                . 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6
                """),
            SpriteKind.enemy)
        _2 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . 6 6 6 6 6 6 . . . . . .
                . . 6 6 6 6 6 6 6 6 6 . . . . .
                . 6 6 6 6 6 6 6 6 6 6 6 . . . .
                . . 6 6 6 6 8 8 8 8 6 6 . 6 . .
                . . 8 6 6 8 8 1 8 1 8 6 6 6 8 .
                6 . 8 8 6 8 8 1 8 1 8 6 6 6 8 .
                . 6 8 6 6 6 6 6 6 6 6 6 6 6 . .
                . 6 8 6 6 6 6 6 6 6 6 6 6 6 . .
                . 6 8 6 6 6 6 6 1 6 6 6 6 6 . .
                . . 6 6 6 6 6 1 8 1 6 6 6 . . .
                . . 6 6 8 6 6 6 1 6 6 6 6 . . .
                . . 6 6 8 6 6 6 6 6 6 6 6 . . .
                . . . 6 8 6 6 6 6 6 6 6 6 6 . .
                . . . 8 6 6 6 6 6 6 6 6 6 6 . .
                . 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6
                """),
            SpriteKind.enemy)
        _3 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . 6 6 6 6 6 . . . . . .
                . . . 6 6 6 6 6 6 6 6 . . . . .
                . . 6 6 6 6 6 6 6 6 6 6 . . . .
                . . 8 6 6 6 6 8 8 8 8 6 . 6 . .
                6 . 8 8 6 6 8 8 1 8 1 8 6 6 8 .
                . 6 8 6 6 6 8 8 1 8 1 8 6 6 8 .
                . 6 8 6 6 6 6 6 6 6 6 6 6 6 . .
                . 6 8 6 6 6 6 6 6 1 6 6 6 6 . .
                . . 6 6 6 6 6 6 1 8 1 6 6 6 . .
                . . 6 6 8 6 6 6 6 1 6 6 6 . . .
                . . 6 6 8 6 6 6 6 6 6 6 6 . . .
                . . . 6 8 6 6 6 6 6 6 6 6 . . .
                . . . 8 6 6 6 6 6 6 6 6 6 6 . .
                . . . 6 6 6 6 6 6 6 6 6 6 6 . .
                . 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6
                """),
            SpriteKind.enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.place_on_random_tile(_1, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_2, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_3, sprites.dungeon.dark_ground_center)
    elif dungeon == 5:
        _1 = sprites.create(img("""
                . . . . . . . . 2 2 2 2 . . . .
                . . . . . . . 2 2 2 4 4 2 . . .
                . . . . . . . 2 2 2 4 4 4 . . .
                . . . . . . 2 2 2 2 2 4 4 4 . .
                . . . . . 2 2 2 2 2 2 2 2 2 2 .
                . . . . . 2 2 2 2 2 2 2 . . . .
                . . . . . 2 2 2 2 2 2 . . . . .
                . . . . . . 2 2 2 2 2 2 2 2 . .
                . . . . . . . . 2 2 2 2 2 . . .
                . . . . . . . . . 2 2 4 4 . . .
                . . . . 2 2 2 . . 2 2 2 . . . .
                . . . 2 2 2 2 2 2 2 2 4 4 4 . .
                2 . 2 2 . . 2 2 2 2 2 2 2 . . .
                . 2 2 . . . . . 2 2 2 2 4 4 . .
                """),
            SpriteKind.enemy)
        _2 = sprites.create(img("""
                . . . . . . . . 2 2 2 2 . . . .
                . . . . . . . 2 2 2 4 4 2 . . .
                . . . . . . . 2 2 2 4 4 4 . . .
                . . . . . . 2 2 2 2 2 4 4 4 . .
                . . . . . 2 2 2 2 2 2 2 2 2 2 .
                . . . . . 2 2 2 2 2 2 . . . . .
                . . . . . 2 2 2 2 2 . . . . . .
                . . . . . . 2 2 2 2 2 2 2 2 . .
                . . . . . . . . 2 2 2 2 . . . .
                . . . . . . . . . 2 4 4 . . . .
                . . . . 2 2 2 . . 2 2 . . . . .
                . . . 2 2 2 2 2 2 2 2 4 4 4 . .
                2 . 2 2 . . 2 2 2 2 2 2 . . . .
                . 2 2 . . . . . 2 2 2 4 4 . . .
                """),
            SpriteKind.enemy)
        _3 = sprites.create(img("""
                . . . . . . . 2 2 2 2 . . . . .
                . . . . . . 2 2 2 4 4 2 . . . .
                . . . . . . 2 2 2 4 4 4 . . . .
                . . . . . 2 2 2 2 2 4 4 4 . . .
                . . . . 2 2 2 2 2 2 2 2 2 2 2 .
                . . . . 2 2 2 2 2 2 . . . . . .
                . . . . 2 2 2 2 2 . . . . . . .
                . . . . . 2 2 2 2 2 2 2 2 2 . .
                . . . . . . . 2 2 2 2 . . . . .
                . . . . . . . . 2 4 4 . . . . .
                . . . . 2 2 2 . 2 2 . . . . . .
                . . . 2 2 2 2 2 2 2 4 4 4 . . .
                2 . 2 2 . . 2 2 2 2 2 . . . . .
                . 2 2 . . . . . 2 2 4 4 . . . .
                """),
            SpriteKind.enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.place_on_random_tile(_1, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_2, sprites.dungeon.dark_ground_center)
        tiles.place_on_random_tile(_3, sprites.dungeon.dark_ground_center)
    else:
        game.set_dialog_cursor(img("""
            . . . . c c c c c c . . . . . .
            . . . c 6 7 7 7 7 6 c . . . . .
            . . c 7 7 7 7 7 7 7 7 c . . . .
            . c 6 7 7 7 7 7 7 7 7 6 c . . .
            . c 7 c 6 6 6 6 c 7 7 7 c . . .
            . f 7 6 f 6 6 f 6 7 7 7 f . . .
            . f 7 7 7 7 7 7 7 7 7 7 f . . .
            . . f 7 7 7 7 6 c 7 7 6 f c . .
            . . . f c c c c 7 7 6 f 7 7 c .
            . . c 7 7 7 7 7 6 c f 7 7 7 7 c
            . c 7 7 7 7 7 c f c 6 7 7 6 c c
            c 1 1 1 1 7 6 f c c 6 6 6 c . .
            f 1 1 1 1 1 6 6 c 6 6 6 6 f . .
            f 6 1 1 1 1 1 6 6 6 6 6 c f . .
            . f 6 1 1 1 1 1 1 6 6 6 f . . .
            . . c c c c c c c c c f . . . .
            """))
        game.set_dialog_frame(img("""
            ..bbabbaabbaabbaabbbbb..
            .bddbaddbaddbaddbabbddb.
            addddbaddbaddbaddbadddda
            addddbbaabbaabbaabbdddda
            abddb11111111111111bddba
            bbab1111111111111111bbab
            babb1111111111111111badb
            abda1111111111111111adda
            adda1111111111111111adba
            bdab1111111111111111bbab
            babb1111111111111111badb
            abda1111111111111111adda
            adda1111111111111111adba
            bdab1111111111111111bbab
            babb1111111111111111badb
            abda1111111111111111adda
            adda1111111111111111adba
            bdab1111111111111111bbab
            babb1111111111111111babb
            abddb11111111111111bddba
            addddbbaabbaabbaabbdddda
            addddabddabddabddabdddda
            .addbbabddabddabddabdda.
            ..aaabbaabbaabbaabbaaa..
            """))
        game.show_long_text("You here nothing in the dungeon ", DialogLayout.BOTTOM)
        tiles.set_current_tilemap(tilemap("""
            level1
            """))
        tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)

def on_on_overlap5(sprite11, otherSprite4):
    global bDead, Attack, Prin
    if Attack == 1:
        if MasterSword > 0:
            pause(2000)
            info.player4.change_score_by(500)
            bDead = bDead + 1
            Attack = 0
    else:
        info.change_life_by(-3)
        pause(2000)
    if bDead == 10:
        otherSprite4.destroy()
        tiles.set_current_tilemap(tilemap("""
            level18
            """))
        Prin = sprites.create(img("""
                . . . . . e e e e e e . . . . .
                . . . . 2 e e 2 2 e e 2 . . . .
                . . . . 2 e e e e e e 2 . . . .
                . . . e e e f 2 2 f e e e . . .
                . . . e e 2 f 2 2 f 2 e e . . .
                . . . e e 2 2 2 2 2 2 e e . . .
                . . . e e e 2 e e 2 e e e . . .
                . . . e e 4 4 2 2 4 4 e e . . .
                . . e e 2 4 4 4 4 4 4 2 e e . .
                . . e e 2 2 4 4 4 4 2 2 e e . .
                . . e e 2 4 e 2 2 e 4 2 e e . .
                . . . 2 4 4 4 4 4 4 4 4 2 2 . .
                . . e e 4 4 4 4 4 4 4 4 e e . .
                . . e 4 4 4 4 4 4 4 4 4 4 e . .
                . . e 4 4 4 4 4 4 4 4 4 4 e . .
                . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 .
                """),
            SpriteKind.Zelda)
        tiles.place_on_random_tile(Prin, assets.tile("""
            myTile
            """))
sprites.on_overlap(SpriteKind.player, SpriteKind.finalB, on_on_overlap5)

def on_overlap_tile13(sprite27, location21):
    tiles.set_current_tilemap(tilemap("""
        level1
        """))
    tiles.place_on_random_tile(Link, assets.tile("""
        myTile7
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile54
        """),
    on_overlap_tile13)

def on_overlap_tile14(sprite29, location23):
    tiles.set_tile_at(tiles.get_tile_location(10, 8),
        sprites.dungeon.dark_ground_center)
    tiles.set_tile_at(tiles.get_tile_location(10, 7),
        sprites.dungeon.dark_ground_center)
    tiles.set_tile_at(tiles.get_tile_location(10, 6),
        sprites.dungeon.dark_ground_center)
    tiles.set_wall_at(tiles.get_tile_location(10, 6), False)
    tiles.set_wall_at(tiles.get_tile_location(10, 7), False)
    tiles.set_wall_at(tiles.get_tile_location(10, 8), False)
scene.on_overlap_tile(SpriteKind.projectile,
    assets.tile("""
        myTile3
        """),
    on_overlap_tile14)

def dBoss2():
    global dBoss
    if dungeon == 0:
        dBoss = sprites.create(img("""
                ..................................................
                ..................................................
                ..................................................
                ..................................................
                .....11..............777777.......................
                .....11..............777777.......................
                .......11..........7777777........................
                .........111.777777777............................
                .........111177111777677111.......................
                .........111177111777677111.......................
                ..........11766177777777771.......................
                ..........77777777777777777.......................
                .......7777776667777777777711.....................
                .....7766777677777777777777111....................
                .....7766777677777777777777111....................
                .....777776677777767777777711.....................
                .....7777677....77177777777.......................
                .......117......66677777771.......................
                .......117......66677777771.......................
                .......11.......1117777777111..........77.........
                ................66677777771...........1777........
                ................11777777...............117........
                ...............66677777711...............7........
                ...............66677777711...............7........
                .............11177777777111...11......1..7........
                .............66777777777771..1111..1111777........
                ............177777777777777776666667777777........
                ............177777777777777776666667777777........
                ..........66677777777777777776666666777777........
                .........111777777777777777666666666666777........
                .......66666777777777777777776666666666666........
                .......11111777777777777777777777777777777........
                .......11111777777777777777777777777777777........
                .......11111777777777777777777777777777777........
                .......66666777777777777777777777777777777........
                .........11117777777777777777777777777777.........
                .........11117777777777777777777777777777.........
                .........17777777771177777777766777777777.........
                ..........7777777777711111111177777777777.........
                ..........7777777711111111111177777777777.........
                .........7777777776...........777777777...........
                .........7777777776...........777777777...........
                .........7777777666...........777777777...........
                ..........666666666..........7777777777...........
                ..........66666666...........777777777............
                ..................................................
                ..................................................
                ..................................................
                ..................................................
                ..................................................
                """),
            SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.place_on_random_tile(dBoss, sprites.dungeon.dark_ground_north_east1)
    elif dungeon == 1:
        dBoss = sprites.create(assets.image("""
            Boss2
            """), SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.place_on_random_tile(dBoss, sprites.dungeon.dark_ground_north_east1)
    elif dungeon == 2:
        dBoss = sprites.create(img("""
                .......................88.......................
                ......................6886......................
                .....................668866.....................
                ....................66688666....................
                ...................6666886666...................
                ...................6666886666...................
                ...................6666886666...................
                ..................666668866666..................
                ..................666668866666..................
                ..................666668866666..................
                ..................666668866666..................
                ..................666668866666..................
                ...................6666886666...................
                ...................6666886666...................
                ...................6666886666...................
                ....................66688666....................
                ....................88888888....................
                ...................8888888888...................
                .....6666666......888881188888......6666666.....
                ...6688888666.....811881188118.....6668888866...
                ..6886666688666..88188888888188..6668866666886..
                .686666666668866.88888811888888.668866666666686.
                686666666666666668118881188811866666666666666686
                866666666666666668188886688881866666666666666668
                666666666666666668888866668888866666666666666666
                666666666666666668188866668881866666666666666666
                .66666666666666..11886666668811..66666666666666.
                ..666666666666..8888868888688888..666666666666..
                ...666666666....8888886666888888....666666666...
                .....66666......8888866666688888......66666.....
                .................88866666666888.................
                ...................6666886666...................
                ...................6666886666...................
                ...................6666886666...................
                ..................666668866666..................
                ..................666668866666..................
                ..................666668866666..................
                ..................666668866666..................
                ..................666668866666..................
                ...................6666886666...................
                ...................6666886666...................
                ...................6666886666...................
                ....................66688666....................
                .....................668866.....................
                ......................6886......................
                .......................88.......................
                """),
            SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.place_on_random_tile(dBoss, sprites.dungeon.dark_ground_north_east1)
    elif dungeon == 3:
        dBoss = sprites.create(img("""
                ................................................
                ................................................
                ................................................
                ..............24................24..............
                .............2224..............2224.............
                ...........11222411..........11222411...........
                ...........11222411..........11222411...........
                ............222224............222224............
                ............214414............214414............
                ............211114............211114............
                .............2224..............2224.............
                ................................................
                ................................................
                ................................................
                .....24.........................................
                ....2224................................24......
                ..11222411.............................2224.....
                ..11222411...........................11222411...
                ...222224.............bbbb...11......11222411...
                ...214414............b8bb8b.1111......222224....
                ...211114........11.bbbbbbbb111.......214414....
                ....2224........1111bb8bb8bb11........211114....
                ................1111bbbbbbbb1..........2224.....
                ....................bbbbbbbb....................
                ....................b118811b....................
                .....................b1881b.....................
                .....................b1111b.....................
                ..........24..........bbbb............24........
                .........2224........................2224.......
                .......11222411....................11222411.....
                .......11222411....................11222411.....
                ........222224......................222224......
                ........214414......................214414......
                ........211114......................211114......
                .........2224........................2224.......
                .......................24.......................
                ......................2224......................
                ....................11222411....................
                ....................11222411....................
                .....................222224.....................
                .....................214414.....................
                .....................211114.....................
                ......................2224......................
                ................................................
                ................................................
                ................................................
                ................................................
                ................................................
                """),
            SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.place_on_random_tile(dBoss, sprites.dungeon.dark_ground_north_east1)
    elif dungeon == 4:
        dBoss = sprites.create(img("""
                ...........e....e...........
                .......e..eee..eee..e.......
                ......ee..e222222e..ee......
                ......eee2222222222eee......
                ...ee.e22222222222222e.ee...
                ...eee2222222222222222eee...
                ...ee222222222222222222ee...
                ....22222222222222222222....
                .eee2222222ee22222222222eee.
                .ee22222222e2222222222222ee.
                .ee22222ee222222222222222ee.
                ..e22222e222eeee222222222e..
                .e222222222e1111e222222222e.
                ee22222e22e111111e22222222ee
                .e2222ee22e11ee11e22222222e.
                ..2222222e11eeee11e2222222..
                ..22222e2e11eeee11e2222222..
                .e2222ee22e11ee11e22222222e.
                ee22222222e111111e22222222ee
                .e22222ee22e1111e222222222e.
                ..e2222ee222eeee222222222e..
                .ee2222222222222222222222ee.
                .ee2222222ee2222222222222ee.
                .eee222222ee222222222222eee.
                ....22222222222222222222....
                ...ee222222222222222222ee...
                ...eee2222222222222222eee...
                ...ee.e22222222222222e.ee...
                ......eee2222222222eee......
                ......ee..e222222e..ee......
                .......e..eee..eee..e.......
                ...........e....e...........
                """),
            SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.place_on_random_tile(dBoss, sprites.dungeon.dark_ground_north_east1)
    elif dungeon == 5:
        dBoss = sprites.create(img("""
                .........11.........................11.........
                ........1111......4.........4......1111........
                ........21112.....4422...2244.....21112........
                .......2241422..422222222222224..2241422.......
                .......24114422.442222222222244.22441142.......
                .......41111242.422422222224224.24211114.......
                ....222221112242422442222244224242211122222....
                ...22244411442242222222222222224224411444222...
                .444441112222444222222222222222444222211144444.
                .....2111122222421122222222211242222211112.....
                ....222111422224211114222411112422224111222....
                ...22241114444444211114441111244444441114222...
                ..2244411...44444222111111122244444...1144422..
                .244..........44.4212111112124.44..........442.
                24................11122222111................42
                4.................1.........1.................4
                """),
            SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.place_on_random_tile(dBoss, sprites.dungeon.dark_ground_north_east1)
    else:
        pass

def on_overlap_tile15(sprite9, location6):
    if controller.B.is_pressed():
        tiles.set_tile_at(tiles.get_tile_location(13, 0),
            assets.tile("""
                transparency16
                """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile1
        """),
    on_overlap_tile15)

def on_on_overlap6(sprite32, otherSprite7):
    otherSprite7.destroy(effects.spray, 500)
    sprite32.destroy(effects.fountain, 500)
    info.player4.change_score_by(100)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_on_overlap6)

def on_overlap_tile16(sprite14, location9):
    global LifeBreak, heartPlus
    LifeBreak = 1
    heartPlus = 1000
    info.set_life(1000)
    info.player4.set_score(1000000)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile40
        """),
    on_overlap_tile16)

def on_overlap_tile17(sprite28, location22):
    global dungeon
    info.player4.change_score_by(1000)
    tiles.set_current_tilemap(tilemap("""
        level1
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
    dungeon = dungeon + 1
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile15
        """),
    on_overlap_tile17)

def on_life_zero():
    linkDeath()
info.on_life_zero(on_life_zero)

def on_overlap_tile18(sprite19, location14):
    tiles.set_tile_at(tiles.get_tile_location(25, 8),
        sprites.dungeon.dark_ground_center)
    tiles.set_tile_at(tiles.get_tile_location(25, 7),
        sprites.dungeon.dark_ground_center)
    tiles.set_wall_at(tiles.get_tile_location(25, 7), False)
    tiles.set_wall_at(tiles.get_tile_location(25, 8), False)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile2
        """),
    on_overlap_tile18)

def on_overlap_tile19(sprite31, location25):
    global saveZelda
    game.show_long_text("You saved the kingdom of Highrul", DialogLayout.BOTTOM)
    info.player4.change_score_by(1000)
    tiles.set_current_tilemap(tilemap("""
        level1
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
    saveZelda = 1
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile
        """),
    on_overlap_tile19)

def on_overlap_tile20(sprite6, location4):
    global dBoss, end
    tiles.set_current_tilemap(tilemap("""
        level21
        """))
    dBoss = sprites.create(img("""
            ..........................fffffffffffffffffff..............................
            ..........................fffffffffffffffffff..............................
            ........................fffffffffffffffffffff..............................
            .......................fffffffffffffffffffffff.............................
            .......................fffffffffffffffffffffff.............................
            .....................fffffffffffffffffffffffffff...........................
            ....................fffffffffffffffffffffffffffff..........................
            ....................fffffffffffffffffffffffffffff..........................
            ..................fffffffffffffffffffffffffffffff..........................
            ..................fffffffffffffffffffffffffffffff..........................
            .................ffffffffffffffffffffffffffffffffff........................
            ...............ffffffffffffffffffffffffffffffffffff........................
            ...............ffffffffffffffffffffffffffffffffffff........................
            ...............fffffffffffffffffffffffffffffffffffff.......................
            ............ffffffffffffffffffffffaaaafffffffffffffffff....................
            ............ffffffffffffffffffffffaaaafffffffffffffffff....................
            .........ffffffffffffffffffffffffffffffffffffffffffffffffff................
            .........ffffffffffffffffffffffffffffffffffffffffffffffffff................
            .........ffffffffffffffffffffffafffffffffffffaffffffffffffff...............
            .......ffffffffffffffffffffffffffffaafaafffffaffffffffffffffff.............
            .......ffffffffffffffffffffffffffffaafaafffffaffffffffffffffff.............
            ......fffffffffffffffffaffaffffaaaaaaaaaaaaaaaaafffaffffffffff.............
            ......fffffffffffffffffaffaaaaaaaaaaaaaaaaaaaaaafffffffffffffff............
            ......fffffffffffffffffaffaaaaaaaaaaaaaaaaaaaaaafffffffffffffff............
            ....fffffffffffffffffffaaaaaaaaaaaaaaaaaaaaaaaaaaaafaafffffffff............
            ....fffffffffffffffffffaaaaaaaaaaaaaaaaaaaaaaaaaaaafaafffffffff............
            ....fffffffffffffffffaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaafffffffffff............
            ....fffffffffffaafffaaaaaaaaaaaaaaaffaaaaaaaaaaaaaaaaafffffffffff..........
            ....fffffffffffaafffaaaaaaaaaaaaaaaffaaaaaaaaaaaaaaaaafffffffffff..........
            ....ffffffffffffffaaaaaaaaaaaaafffffffffaaaaaaaaaaaaaaaffffffffff..........
            ....fffffffffffaaaaaaaaffffffffffffffffffffaaaaaaaaaaaaffffffffff..........
            ....fffffffffffaaaaaaaaffffffffffffffffffffaaaaaaaaaaaaffffffffff..........
            ....fffffffffffffaaaaaaffffffffffffffffffffffaaaaaaaaaaffaaffffff..........
            ....fffffffffffffaaaaaaffffffffffffffffffffffaaaaaaaaaaffaaffffff..........
            ...ffffffffffffaaaaaafffffffffffffffffffffffffaaaaaaaaaaaffffffff..........
            ...ffffffffffffaaaaaafffffffffffffffffffffffffffaaaaaaaaaffffffff..........
            ...ffffffffffffaaaaaafffffffffffffffffffffffffffaaaaaaaaaffffffff..........
            ...ffffffffffaaaaaaaffffffffffffffffffffffffffffaaaaaaaaaffffffff..........
            ...fffffffaafaaaaaaafffffffaaffaaaaffffffffffffffaaaaaaaafffffffff.........
            ...fffffffaafaaaaaaafffffffaaffaaaaffffffffffffffaaaaaaaafffffffff.........
            ...ffffffffffaaaaaaafffffffaaaafaaaaaafffffffffffaaaaaaaafffffffff.........
            ...ffffffafffaaaaaaaffffffaaaaaaaaaaaffffffffffffffaaaaaaffaffffff.........
            ...ffffffafffaaaaaaaffffffaaaaaaaaaaaffffffffffffffaaaaaaffaffffff.........
            ...ffffffffffaaaaaaaffffffaaaaaaaaaaaaaafffffffffaaaaaaaaffaffffff.........
            ...ffffffffffaaaaaaaffffffaaaaaaaaaaaaaafffffffffaaaaaaaaffaffffff.........
            ...fffffffffaaaaaaaaffffffaffaaaaaaaaafffffffffffaaaaaaaafffffffff.........
            ...fffffffffaaaaaaaafffffffffaaaaaaaaaaaffffffffaaaaaaaaaaafffffff.........
            ...fffffffffaaaaaaaafffffffffaaaaaaaaaaaffffffffaaaaaaaaaaafffffff.........
            ...fffffffaafaaaaaaafffffffffaaaaafaaaaaffffffaaaaaaaaaaaaafffffff.........
            ...fffffffffaaaaaaaafffffffffaaaffffffffffffffaaaaaaaaaaaaafaaffff.........
            ...fffffffffaaaaaaaafffffffffaaaffffffffffffffaaaaaaaaaaaaafaaffff.........
            ....fffffffffaaaaaaaffffffffffffffffffffffffffaaaaaaaaaaaaafffffff.........
            ....fffffffffaaaaaaaffffffffffffffffffffffffffaaaaaaaaaaaaafffffff.........
            ....fffffffffaaaaaaaaffffffffffffffffffffffffaaaaaaaaaaaaaafaaffff.........
            ....fffffffffaaffaaaaaaffffffffffffffffffffaaaaaaaaaaaaaaaafffffff.........
            ....fffffffffaaffaaaaaaffffffffffffffffffffaaaaaaaaaaaaaaaafffffff.........
            ......ffffffaffffaaaaaaafffffffffffffffffaaaaaaaaaaaaaaaafffffffff.........
            ......fffffffaafffaaaaaaaaafffffffffffaaaaaaaaaaaaaaaaaffaafffffff.........
            ......fffffffaafffaaaaaaaaafffffffffffaaaaaaaaaaaaaaaaaffaafffffff.........
            .......fffffffffffaaaaaaaaaaaaaaffffffaaaaaaaaaaaaaaaafaafffffffff.........
            .......fffffffffffaaaaaaaaaaaaaaffffffaaaaaaaaaaaaaaaafaafffffffff.........
            .......fffffffffffffaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaffffffffffffff.........
            .........fffffffffffffffaaaaaaaaaaaaaaaaaaaaaaaaaaafffaffffffffff..........
            .........fffffffffffffffaaaaaaaaaaaaaaaaaaaaaaaaaaafffaffffffffff..........
            ..........ffffffffffffffffaaaaaaaaaaaaaaaaaaaaaaaaafaafffffffff............
            ..........ffffffffffffffffffffffaaaaaaaaaaaaaafffffffffffffffff............
            ..........ffffffffffffffffffffffaaaaaaaaaaaaaafffffffffffffffff............
            ............fffffffffffffffffaaffffaaaffafffffffffffffffffffff.............
            ............fffffffffffffffffaaffffaaaffafffffffffffffffffffff.............
            .............fffffffffffffffffffffffffffffffffffffffffffffff...............
            ..................fffffffffffffffffffffffffffffffffffffffff................
            ..................fffffffffffffffffffffffffffffffffffffffff................
            .....................ffffffffffffffffffffffffffffffffff....................
            ........................ffffffffffffffffffffffffffff.......................
            ........................ffffffffffffffffffffffffffff.......................
            """),
        SpriteKind.finalB)
    dBoss.follow(Link)
    tiles.place_on_random_tile(dBoss, assets.tile("""
        myTile26
        """))
    end = 1
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.green_switch_up,
    on_overlap_tile20)

def on_overlap_tile21(sprite24, location19):
    tiles.set_current_tilemap(tilemap("""
        level25
        """))
    tiles.place_on_random_tile(Link, assets.tile("""
        myTile41
        """))
scene.on_overlap_tile(SpriteKind.enemy,
    assets.tile("""
        myTile39
        """),
    on_overlap_tile21)

def on_overlap_tile22(sprite33, location26):
    dungeonRaid()
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.door_open_north,
    on_overlap_tile22)

def on_overlap_tile23(sprite7, location5):
    tiles.set_current_tilemap(tilemap("""
        level3
        """))
    tiles.place_on_random_tile(Link, sprites.castle.tile_path5)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile4
        """),
    on_overlap_tile23)

def on_overlap_tile24(sprite12, location8):
    global bombBlock
    tiles.set_current_tilemap(tilemap("""
        level1
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
    bombBlock = 3
    game.show_long_text("God mode                             And a little bit of suicide",
        DialogLayout.BOTTOM)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile22
        """),
    on_overlap_tile24)

def on_overlap_tile25(sprite34, location27):
    tiles.set_current_tilemap(tilemap("""
        level2
        """))
    tiles.place_on_random_tile(Link, assets.tile("""
        myTile37
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile32
        """),
    on_overlap_tile25)

def on_overlap_tile26(sprite30, location24):
    tiles.set_current_tilemap(tilemap("""
        level11
        """))
    tiles.place_on_random_tile(Link, sprites.dungeon.stair_large)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile19
        """),
    on_overlap_tile26)

def spawnEnemy():
    global _1, _2, _3
    _1 = sprites.create(img("""
            . . . . . 4 4 5 5 4 4 . . . . .
            4 4 . 4 4 5 4 4 4 4 5 4 4 . 4 4
            . 4 4 5 4 4 4 4 4 4 4 4 5 4 4 .
            . . 4 4 4 4 5 4 4 5 4 4 4 4 . .
            4 4 4 4 5 4 4 4 4 4 4 5 4 4 4 4
            . 4 4 4 1 1 4 4 4 4 1 1 4 4 4 .
            . . 4 1 1 4 1 1 1 1 4 1 1 4 . .
            . 4 4 1 1 4 4 1 1 4 4 1 1 4 4 .
            4 4 4 1 1 4 4 1 1 4 4 1 1 4 4 4
            . . . 4 1 4 4 1 1 4 4 1 4 . . .
            . . . 4 1 1 4 1 1 4 1 1 4 . . .
            . . . 4 4 4 1 1 1 1 4 4 4 . . .
            . . 4 4 . . 4 4 4 4 . . 4 4 . .
            . . . . . 4 4 4 4 4 4 . . . . .
            . . . . 4 4 4 4 4 4 4 4 . . . .
            . . . . . . . . . . . . . . . .
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            . . e e e e . . . . e e e e . .
            . . . 4 e 4 e e e e 4 e 1 . . .
            . . . . . 1 4 e e 4 1 . . . . .
            . 1 . 4 e 1 1 4 4 1 1 e . . . .
            . 1 4 e e e e 4 4 e e e e . . .
            . e 4 e e 1 e e e e 1 e e 4 1 .
            . e 4 e e 1 4 4 4 4 1 e e 4 e .
            e e 4 e e 4 e e e e 4 e e 4 e .
            e e . 4 e e e 4 4 e e e 4 e e .
            e 1 . 4 e e e e e e e e 4 e e e
            . 1 4 4 4 e e e e e e 4 e e e e
            . . 4 1 4 4 4 4 4 4 4 4 e e e e
            . . 4 4 1 1 4 4 4 4 4 1 e 1 e .
            . . e e e 4 1 1 1 1 1 4 4 1 . .
            . e e e e e 4 4 4 4 4 e e 1 e .
            . 1 e 1 e 1 . . . . . . . . . .
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile10
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile44
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile29
        """))
def spawnEnemy4():
    global _1, _2, _3
    _1 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _2 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _3 = sprites.create(img("""
            . . . 1 . . . 8 . . . 1 . . . .
            . . . 1 1 6 6 8 6 6 6 1 . . . .
            . . . 1 1 6 6 6 6 6 6 1 . . . .
            . . . . 6 8 8 8 8 8 6 . . . . .
            . . . . 6 6 6 8 6 6 6 . . . . .
            . . . . 8 6 6 8 6 6 1 1 . . . .
            6 6 6 6 6 8 8 8 8 8 6 1 1 . . .
            6 6 8 6 6 8 6 6 6 6 8 6 6 6 . .
            6 8 8 8 6 8 6 6 6 6 6 8 8 8 8 .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 8 .
            6 6 8 6 6 8 8 6 8 8 8 1 1 1 . .
            6 6 8 6 6 8 8 8 8 6 6 1 1 1 . .
            6 6 6 6 6 8 6 6 6 6 6 1 1 1 . .
            8 8 8 8 8 8 8 6 6 6 6 1 1 1 . .
            . . . 8 8 8 . . 8 8 8 . 1 . . .
            . . . 8 8 8 . . 8 8 8 . . . . .
            """),
        SpriteKind.enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.place_on_random_tile(_1, assets.tile("""
        myTile10
        """))
    tiles.place_on_random_tile(_2, assets.tile("""
        myTile44
        """))
    tiles.place_on_random_tile(_3, assets.tile("""
        myTile29
        """))
def linkDeath():
    game.over(False, effects.dissolve)

def on_overlap_tile27(sprite10, location7):
    global heartPlus
    tiles.set_tile_at(tiles.get_tile_location(48, 2),
        sprites.dungeon.dark_ground_center)
    heartPlus = heartPlus + 4
    info.set_life(heartPlus)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile25
        """),
    on_overlap_tile27)

def on_on_overlap7(sprite, otherSprite):
    if Attack == 1:
        otherSprite.destroy(effects.spray, 500)
        info.player4.change_score_by(100)
    else:
        info.change_life_by(-1)
        pause(2000)
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap7)

Manifestations: Sprite = None
end = 0
saveZelda = 0
Prin: Sprite = None
Dn: Sprite = None
Un: Sprite = None
Rn: Sprite = None
Ln: Sprite = None
Dm: Sprite = None
Um: Sprite = None
Rm: Sprite = None
Lm: Sprite = None
Bb = 0
dBoss: Sprite = None
Bomb2: Sprite = None
_3: Sprite = None
_2: Sprite = None
_1: Sprite = None
LifeBreak = 0
fBoss = 0
bombBlock = 0
bDead = 0
dungeon = 0
heartPlus = 0
Attack = 0
MasterSword = 0
Link: Sprite = None
tiles.set_current_tilemap(tilemap("""
    level1
    """))
info.player4.set_score(200)
info.set_life(4)
Link = sprites.create(img("""
        . . . . . 7 7 7 7 7 7 . . . . .
        . . . . 7 7 7 7 7 7 7 7 . . . .
        . . 4 . 7 e e e e e e 7 . 4 . .
        . . 4 . e e e e e e e e . 4 . .
        . . 4 4 e 4 7 4 4 7 4 e 4 4 . .
        . . 4 4 e 4 e 4 4 e 4 e 4 4 . .
        . . e 4 4 4 4 4 4 4 4 7 7 e . .
        . . e e 7 4 4 e e 4 4 7 7 e . .
        . . 4 7 7 7 4 4 4 4 7 7 e e e .
        . . 4 7 7 7 7 7 7 7 7 7 4 e e .
        . . . e 7 7 e e e 7 7 4 4 4 e .
        . . . 7 e e e 7 e e e e 4 4 4 .
        . . . 7 7 7 e e e 7 7 7 7 4 . .
        . . . . e 7 7 7 7 7 7 7 . . . .
        . . . . e e e . . e e e . . . .
        . . . . e e e . . . . . . . . .
        """),
    SpriteKind.player)
tiles.place_on_random_tile(Link, sprites.dungeon.collectible_insignia)
scene.camera_follow_sprite(Link)
controller.move_sprite(Link)
MasterSword = 0
Attack = 0
spawnEnemy()
spawnEnemy2()
spawnEnemy3()
spawnEnemy4()
heartPlus = 4
dungeon = 0
bDead = 0
bombBlock = 0
game.show_long_text("You must defeat the monster of darkness gannon and save the lost princess Zelda",
    DialogLayout.BOTTOM)
fBoss = 0
LifeBreak = 0

def on_update_interval():
    global Attack, Bb
    Link.set_image(img("""
        . . . . . 7 7 7 7 7 7 . . . . .
        . . . . 7 7 7 7 7 7 7 7 . . . .
        . . 4 . 7 e e e e e e 7 . 4 . .
        . . 4 . e e e e e e e e . 4 . .
        . . 4 4 e 4 7 4 4 7 4 e 4 4 . .
        . . 4 4 e 4 e 4 4 e 4 e 4 4 . .
        . . e 4 4 4 4 4 4 4 4 4 4 e . .
        . . e e 7 4 4 e e 4 4 7 7 e . .
        . . 4 7 7 7 4 4 4 4 7 7 e e e .
        . . 4 7 7 7 7 7 7 7 7 7 4 e e .
        . . . e 7 7 e e e 7 7 4 4 4 e .
        . . . 7 e e e 7 e e e e 4 4 4 .
        . . . 7 7 7 e e e 7 7 7 7 4 . .
        . . . . e 7 7 7 7 7 7 7 . . . .
        . . . . e e e . . e e e . . . .
        . . . . e e e . . . . . . . . .
        """))
    Attack = 0
    Bb = 0
    Link.set_kind(SpriteKind.player)
game.on_update_interval(5000, on_update_interval)

def on_update_interval2():
    global Manifestations
    if end == 1:
        Manifestations = sprites.create(img("""
                . . b b b b . . . . . b b b b .
                . . . . b b f f f f f b b . . .
                . . . . . . f f f f f . . . . .
                . . . . . f 1 1 f 1 1 f . . . .
                . . . . f f f b b b f f f . . .
                . . . f f 1 1 1 1 1 1 1 f . . .
                . . f f 1 1 1 1 1 1 1 1 1 f . .
                . . f f 1 b f f f f f b 1 f . .
                . . f b b b b b b b b b f f f .
                . . f b b b b b b b b 1 1 f f .
                . . . f b b b f f f b 1 1 1 f .
                . . . b f f f f 1 f f 1 1 1 f .
                . . . b b b b f f f b b 1 1 . .
                . . . . b b b b b b b b b . . .
                . . . . f f f . . . f f f . . .
                . . . . f f f . . . . . . . . .
                """),
            SpriteKind.enemy)
        tiles.place_on_tile(Manifestations,
            tiles.get_tile_location(randint(1, 18), randint(1, 18)))
        Manifestations.follow(Link)
game.on_update_interval(2000, on_update_interval2)

def on_update_interval3():
    if LifeBreak == 0:
        if info.life() > 37:
            info.set_life(36)
game.on_update_interval(1000, on_update_interval3)

def on_forever():
    if saveZelda > 0:
        if dungeon > 5:
            if MasterSword > 0:
                if LifeBreak == 1:
                    game.show_long_text("100% completion ", DialogLayout.BOTTOM)
                    game.over(True)
forever(on_forever)

def on_update_interval4():
    spawnEnemy()
game.on_update_interval(20000, on_update_interval4)

def on_update_interval5():
    pass
game.on_update_interval(10000, on_update_interval5)
