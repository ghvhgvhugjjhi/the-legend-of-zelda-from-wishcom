namespace SpriteKind {
    export const Sheild = SpriteKind.create()
    export const Sword = SpriteKind.create()
    export const Boss = SpriteKind.create()
    export const Bomb = SpriteKind.create()
    export const Zelda = SpriteKind.create()
    export const finalB = SpriteKind.create()
}

scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile46
        `, function on_overlap_tile(sprite25: Sprite, location20: tiles.Location) {
    tiles.placeOnRandomTile(Link, assets.tile`
        myTile10
        `)
})
scene.onOverlapTile(SpriteKind.Bomb, assets.tile`
        myTile1
        `, function on_overlap_tile2(sprite21: Sprite, location16: tiles.Location) {
    
    tiles.setCurrentTilemap(tilemap`
        level17
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile18
        `)
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile18
        `)
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile18
        `)
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile18
        `)
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile18
        `)
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile18
        `)
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile18
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile18
        `)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile28
        `, function on_overlap_tile3(sprite15: Sprite, location10: tiles.Location) {
    game.showLongText("I can take you anywhere for a price", DialogLayout.Bottom)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile23
        `, function on_overlap_tile4(sprite17: Sprite, location12: tiles.Location) {
    
    tiles.setCurrentTilemap(tilemap`
        level1
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    bombBlock = 1
    game.showLongText("Bomb", DialogLayout.Bottom)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile20
        `, function on_overlap_tile5(sprite5: Sprite, location3: tiles.Location) {
    tiles.setCurrentTilemap(tilemap`
        level9
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.stairLarge)
})
sprites.onOverlap(SpriteKind.Bomb, SpriteKind.Enemy, function on_on_overlap(sprite8: Sprite, otherSprite3: Sprite) {
    otherSprite3.destroy(effects.spray, 500)
    sprite8.destroy(effects.fountain, 500)
    info.player4.changeScoreBy(100)
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function on_b_pressed() {
    
    if (bombBlock == 0) {
        if (MasterSword == 1) {
            Link.setImage(img`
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
                `)
            Link.setKind(SpriteKind.Sheild)
        } else {
            Link.setImage(img`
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
                `)
            Link.setKind(SpriteKind.Sheild)
        }
        
    } else if (bombBlock == 1) {
        Bomb2 = sprites.createProjectileFromSprite(img`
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
                `, Link, 0, 0)
        Bomb2.setKind(SpriteKind.Bomb)
    } else if (bombBlock == 2) {
        _1.follow(_2)
        _2.follow(_3)
        _3.follow(_1)
        dBoss.follow(_1)
        pause(2000)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        dBoss.follow(Link)
    } else if (bombBlock == 3) {
        Link.setKind(SpriteKind.Bomb)
        pause(2000)
        Link.setKind(SpriteKind.Player)
    }
    
    Bb = 1
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Boss, function on_on_overlap2(sprite13: Sprite, otherSprite5: Sprite) {
    
    if (Attack == 1) {
        pause(2000)
        otherSprite5.destroy(effects.spray, 500)
        info.player4.changeScoreBy(500)
        bDead = bDead + 1
    } else {
        info.changeLifeBy(-3)
        pause(2000)
    }
    
    if (bDead == 5) {
        otherSprite5.destroy()
        info.changeLifeBy(3)
    }
    
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile6
        `, function on_overlap_tile6(sprite22: Sprite, location17: tiles.Location) {
    if (info.player4.score() > 99) {
        tiles.placeOnRandomTile(Link, assets.tile`
            myTile9
            `)
        info.player4.changeScoreBy(-200)
        info.changeLifeBy(-0.5)
    } else {
        game.setDialogCursor(img`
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
            `)
        game.setDialogFrame(img`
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
            `)
        game.showLongText("Your broke sorry", DialogLayout.Bottom)
    }
    
})
sprites.onOverlap(SpriteKind.Bomb, SpriteKind.Boss, function on_on_overlap3(sprite4: Sprite, otherSprite2: Sprite) {
    
    otherSprite2.destroy(effects.spray, 500)
    sprite4.destroy(effects.fountain, 500)
    info.player4.changeScoreBy(100)
    heartPlus = heartPlus + 10
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile35
        `, function on_overlap_tile7(sprite3: Sprite, location2: tiles.Location) {
    tiles.setCurrentTilemap(tilemap`
        level5
        `)
    tiles.placeOnRandomTile(Link, assets.tile`
        myTile37
        `)
})
function spawnEnemy3() {
    
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile10
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile44
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile29
        `)
}

scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile45
        `, function on_overlap_tile8(sprite16: Sprite, location11: tiles.Location) {
    tiles.placeOnRandomTile(Link, assets.tile`
        myTile44
        `)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function on_a_pressed() {
    
    if (MasterSword == 1) {
        Link.setImage(img`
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
            `)
        Attack = 1
        if (controller.left.isPressed()) {
            Lm = sprites.createProjectileFromSprite(img`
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
                    `, Link, -50, 0)
        } else if (controller.right.isPressed()) {
            Rm = sprites.createProjectileFromSprite(img`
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
                    `, Link, 50, 0)
        } else if (controller.up.isPressed()) {
            Um = sprites.createProjectileFromSprite(img`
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
                    `, Link, 0, -50)
        } else if (controller.down.isPressed()) {
            Dm = sprites.createProjectileFromSprite(img`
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
                    `, Link, 0, 50)
        }
        
    } else {
        Link.setImage(img`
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
            `)
        Attack = 1
        if (controller.left.isPressed()) {
            Ln = sprites.createProjectileFromSprite(img`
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
                    `, Link, -50, 0)
        } else if (controller.right.isPressed()) {
            Rn = sprites.createProjectileFromSprite(img`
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
                    `, Link, 50, 0)
        } else if (controller.up.isPressed()) {
            Un = sprites.createProjectileFromSprite(img`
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
                    `, Link, 0, -50)
        } else if (controller.down.isPressed()) {
            Dn = sprites.createProjectileFromSprite(img`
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
                    `, Link, 0, 50)
        }
        
    }
    
})
function dungeonRaid() {
    tiles.setCurrentTilemap(tilemap`
        level4
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    dBoss2()
    dEnemy()
}

sprites.onOverlap(SpriteKind.Projectile, SpriteKind.finalB, function on_on_overlap4(sprite26: Sprite, otherSprite6: Sprite) {
    
    if (MasterSword > 0) {
        fBoss = fBoss + 1
        sprite26.destroy()
    }
    
    if (bDead == 10) {
        otherSprite6.destroy()
        tiles.setCurrentTilemap(tilemap`
            level18
            `)
        Prin = sprites.create(img`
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
                `, SpriteKind.Zelda)
        tiles.placeOnRandomTile(Prin, assets.tile`
            myTile
            `)
    }
    
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile21
        `, function on_overlap_tile9(sprite18: Sprite, location13: tiles.Location) {
    
    if (bombBlock == 0) {
        bombBlock = 1
        game.showLongText("Bomb", DialogLayout.Bottom)
    } else if (bombBlock == 1) {
        bombBlock = 0
        game.showLongText("Shild", DialogLayout.Bottom)
    }
    
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile24
        `, function on_overlap_tile10(sprite23: Sprite, location18: tiles.Location) {
    
    tiles.setCurrentTilemap(tilemap`
        level1
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    bombBlock = 2
    game.showLongText("No enemy attack ", DialogLayout.Bottom)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile43
        `, function on_overlap_tile11(sprite2: Sprite, location: tiles.Location) {
    tiles.setCurrentTilemap(tilemap`
        level1
        `)
    tiles.placeOnRandomTile(Link, assets.tile`
        myTile31
        `)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile5
        `, function on_overlap_tile12(sprite20: Sprite, location15: tiles.Location) {
    
    if (info.life() > 9) {
        Link.setImage(img`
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
            `)
        MasterSword = 1
        tiles.setCurrentTilemap(tilemap`
            level1
            `)
        tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    } else {
        linkDeath()
    }
    
})
function spawnEnemy2() {
    
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile10
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile44
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile29
        `)
}

function dEnemy() {
    
    if (dungeon == 0) {
        _1 = sprites.create(img`
                . . . . 8 . 8 . . 8 . 8 . . . .
                . . . 8 8 . b 8 8 b . 8 8 . . .
                . . 8 8 8 8 b 8 8 b 8 8 8 8 . .
                . . 8 8 8 8 8 8 8 8 8 8 8 8 . .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                8 8 . 8 . 8 8 8 8 8 8 . 8 . 8 8
                8 . . . . . 8 . . 8 . . . . . 8
                `, SpriteKind.Enemy)
        _2 = sprites.create(img`
                . . . . 8 . 8 . . 8 . 8 . . . .
                . . . 8 8 . b 8 8 b . 8 8 . . .
                . . 8 8 8 8 b 8 8 b 8 8 8 8 . .
                . . 8 8 8 8 8 8 8 8 8 8 8 8 . .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                8 8 . 8 . 8 8 8 8 8 8 . 8 . 8 8
                8 . . . . . 8 . . 8 . . . . . 8
                `, SpriteKind.Enemy)
        _3 = sprites.create(img`
                . . . . 8 . 8 . . 8 . 8 . . . .
                . . . 8 8 . b 8 8 b . 8 8 . . .
                . . 8 8 8 8 b 8 8 b 8 8 8 8 . .
                . . 8 8 8 8 8 8 8 8 8 8 8 8 . .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                8 8 . 8 . 8 8 8 8 8 8 . 8 . 8 8
                8 . . . . . 8 . . 8 . . . . . 8
                `, SpriteKind.Enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.placeOnRandomTile(_1, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_2, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_3, sprites.dungeon.darkGroundCenter)
    } else if (dungeon == 1) {
        _1 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _2 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _3 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.placeOnRandomTile(_1, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_2, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_3, sprites.dungeon.darkGroundCenter)
    } else if (dungeon == 2) {
        _1 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _2 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _3 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.placeOnRandomTile(_1, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_2, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_3, sprites.dungeon.darkGroundCenter)
    } else if (dungeon == 3) {
        _1 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _2 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _3 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.placeOnRandomTile(_1, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_2, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_3, sprites.dungeon.darkGroundCenter)
    } else if (dungeon == 4) {
        _1 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _2 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _3 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.placeOnRandomTile(_1, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_2, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_3, sprites.dungeon.darkGroundCenter)
    } else if (dungeon == 5) {
        _1 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _2 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _3 = sprites.create(img`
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
                `, SpriteKind.Enemy)
        _1.follow(Link)
        _2.follow(Link)
        _3.follow(Link)
        tiles.placeOnRandomTile(_1, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_2, sprites.dungeon.darkGroundCenter)
        tiles.placeOnRandomTile(_3, sprites.dungeon.darkGroundCenter)
    } else {
        game.setDialogCursor(img`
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
            `)
        game.setDialogFrame(img`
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
            `)
        game.showLongText("You here nothing in the dungeon ", DialogLayout.Bottom)
        tiles.setCurrentTilemap(tilemap`
            level1
            `)
        tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    }
    
}

sprites.onOverlap(SpriteKind.Player, SpriteKind.finalB, function on_on_overlap5(sprite11: Sprite, otherSprite4: Sprite) {
    
    if (Attack == 1) {
        if (MasterSword > 0) {
            pause(2000)
            info.player4.changeScoreBy(500)
            bDead = bDead + 1
            Attack = 0
        }
        
    } else {
        info.changeLifeBy(-3)
        pause(2000)
    }
    
    if (bDead == 10) {
        otherSprite4.destroy()
        tiles.setCurrentTilemap(tilemap`
            level18
            `)
        Prin = sprites.create(img`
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
                `, SpriteKind.Zelda)
        tiles.placeOnRandomTile(Prin, assets.tile`
            myTile
            `)
    }
    
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile54
        `, function on_overlap_tile13(sprite27: Sprite, location21: tiles.Location) {
    tiles.setCurrentTilemap(tilemap`
        level1
        `)
    tiles.placeOnRandomTile(Link, assets.tile`
        myTile7
        `)
})
scene.onOverlapTile(SpriteKind.Projectile, assets.tile`
        myTile3
        `, function on_overlap_tile14(sprite29: Sprite, location23: tiles.Location) {
    tiles.setTileAt(tiles.getTileLocation(10, 8), sprites.dungeon.darkGroundCenter)
    tiles.setTileAt(tiles.getTileLocation(10, 7), sprites.dungeon.darkGroundCenter)
    tiles.setTileAt(tiles.getTileLocation(10, 6), sprites.dungeon.darkGroundCenter)
    tiles.setWallAt(tiles.getTileLocation(10, 6), false)
    tiles.setWallAt(tiles.getTileLocation(10, 7), false)
    tiles.setWallAt(tiles.getTileLocation(10, 8), false)
})
function dBoss2() {
    
    if (dungeon == 0) {
        dBoss = sprites.create(img`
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
                `, SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.placeOnRandomTile(dBoss, sprites.dungeon.darkGroundNorthEast1)
    } else if (dungeon == 1) {
        dBoss = sprites.create(assets.image`
            Boss2
            `, SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.placeOnRandomTile(dBoss, sprites.dungeon.darkGroundNorthEast1)
    } else if (dungeon == 2) {
        dBoss = sprites.create(img`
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
                `, SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.placeOnRandomTile(dBoss, sprites.dungeon.darkGroundNorthEast1)
    } else if (dungeon == 3) {
        dBoss = sprites.create(img`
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
                `, SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.placeOnRandomTile(dBoss, sprites.dungeon.darkGroundNorthEast1)
    } else if (dungeon == 4) {
        dBoss = sprites.create(img`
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
                `, SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.placeOnRandomTile(dBoss, sprites.dungeon.darkGroundNorthEast1)
    } else if (dungeon == 5) {
        dBoss = sprites.create(img`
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
                `, SpriteKind.Boss)
        dBoss.follow(Link)
        tiles.placeOnRandomTile(dBoss, sprites.dungeon.darkGroundNorthEast1)
    } else {
        
    }
    
}

scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile1
        `, function on_overlap_tile15(sprite9: Sprite, location6: tiles.Location) {
    if (controller.B.isPressed()) {
        tiles.setTileAt(tiles.getTileLocation(13, 0), assets.tile`
                transparency16
                `)
    }
    
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function on_on_overlap6(sprite32: Sprite, otherSprite7: Sprite) {
    otherSprite7.destroy(effects.spray, 500)
    sprite32.destroy(effects.fountain, 500)
    info.player4.changeScoreBy(100)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile40
        `, function on_overlap_tile16(sprite14: Sprite, location9: tiles.Location) {
    
    LifeBreak = 1
    heartPlus = 1000
    info.setLife(1000)
    info.player4.setScore(1000000)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile15
        `, function on_overlap_tile17(sprite28: Sprite, location22: tiles.Location) {
    
    info.player4.changeScoreBy(1000)
    tiles.setCurrentTilemap(tilemap`
        level1
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    dungeon = dungeon + 1
})
info.onLifeZero(function on_life_zero() {
    linkDeath()
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile2
        `, function on_overlap_tile18(sprite19: Sprite, location14: tiles.Location) {
    tiles.setTileAt(tiles.getTileLocation(25, 8), sprites.dungeon.darkGroundCenter)
    tiles.setTileAt(tiles.getTileLocation(25, 7), sprites.dungeon.darkGroundCenter)
    tiles.setWallAt(tiles.getTileLocation(25, 7), false)
    tiles.setWallAt(tiles.getTileLocation(25, 8), false)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile
        `, function on_overlap_tile19(sprite31: Sprite, location25: tiles.Location) {
    
    game.showLongText("You saved the kingdom of Highrul", DialogLayout.Bottom)
    info.player4.changeScoreBy(1000)
    tiles.setCurrentTilemap(tilemap`
        level1
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    saveZelda = 1
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.greenSwitchUp, function on_overlap_tile20(sprite6: Sprite, location4: tiles.Location) {
    
    tiles.setCurrentTilemap(tilemap`
        level21
        `)
    dBoss = sprites.create(img`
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
            `, SpriteKind.finalB)
    dBoss.follow(Link)
    tiles.placeOnRandomTile(dBoss, assets.tile`
        myTile26
        `)
    end = 1
})
scene.onOverlapTile(SpriteKind.Enemy, assets.tile`
        myTile39
        `, function on_overlap_tile21(sprite24: Sprite, location19: tiles.Location) {
    tiles.setCurrentTilemap(tilemap`
        level25
        `)
    tiles.placeOnRandomTile(Link, assets.tile`
        myTile41
        `)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.doorOpenNorth, function on_overlap_tile22(sprite33: Sprite, location26: tiles.Location) {
    dungeonRaid()
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile4
        `, function on_overlap_tile23(sprite7: Sprite, location5: tiles.Location) {
    tiles.setCurrentTilemap(tilemap`
        level3
        `)
    tiles.placeOnRandomTile(Link, sprites.castle.tilePath5)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile22
        `, function on_overlap_tile24(sprite12: Sprite, location8: tiles.Location) {
    
    tiles.setCurrentTilemap(tilemap`
        level1
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
    bombBlock = 3
    game.showLongText("God mode                             And a little bit of suicide", DialogLayout.Bottom)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile32
        `, function on_overlap_tile25(sprite34: Sprite, location27: tiles.Location) {
    tiles.setCurrentTilemap(tilemap`
        level2
        `)
    tiles.placeOnRandomTile(Link, assets.tile`
        myTile37
        `)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile19
        `, function on_overlap_tile26(sprite30: Sprite, location24: tiles.Location) {
    tiles.setCurrentTilemap(tilemap`
        level11
        `)
    tiles.placeOnRandomTile(Link, sprites.dungeon.stairLarge)
})
function spawnEnemy() {
    
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile10
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile44
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile29
        `)
}

function spawnEnemy4() {
    
    _1 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _2 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _3 = sprites.create(img`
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
            `, SpriteKind.Enemy)
    _1.follow(Link)
    _2.follow(Link)
    _3.follow(Link)
    tiles.placeOnRandomTile(_1, assets.tile`
        myTile10
        `)
    tiles.placeOnRandomTile(_2, assets.tile`
        myTile44
        `)
    tiles.placeOnRandomTile(_3, assets.tile`
        myTile29
        `)
}

function linkDeath() {
    game.over(false, effects.dissolve)
}

scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile25
        `, function on_overlap_tile27(sprite10: Sprite, location7: tiles.Location) {
    
    tiles.setTileAt(tiles.getTileLocation(48, 2), sprites.dungeon.darkGroundCenter)
    heartPlus = heartPlus + 4
    info.setLife(heartPlus)
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function on_on_overlap7(sprite: Sprite, otherSprite: Sprite) {
    if (Attack == 1) {
        otherSprite.destroy(effects.spray, 500)
        info.player4.changeScoreBy(100)
    } else {
        info.changeLifeBy(-1)
        pause(2000)
    }
    
})
let Manifestations : Sprite = null
let end = 0
let saveZelda = 0
let Prin : Sprite = null
let Dn : Sprite = null
let Un : Sprite = null
let Rn : Sprite = null
let Ln : Sprite = null
let Dm : Sprite = null
let Um : Sprite = null
let Rm : Sprite = null
let Lm : Sprite = null
let Bb = 0
let dBoss : Sprite = null
let Bomb2 : Sprite = null
let _3 : Sprite = null
let _2 : Sprite = null
let _1 : Sprite = null
let LifeBreak = 0
let fBoss = 0
let bombBlock = 0
let bDead = 0
let dungeon = 0
let heartPlus = 0
let Attack = 0
let MasterSword = 0
let Link : Sprite = null
tiles.setCurrentTilemap(tilemap`
    level1
    `)
info.player4.setScore(200)
info.setLife(4)
Link = sprites.create(img`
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
        `, SpriteKind.Player)
tiles.placeOnRandomTile(Link, sprites.dungeon.collectibleInsignia)
scene.cameraFollowSprite(Link)
controller.moveSprite(Link)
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
game.showLongText("You must defeat the monster of darkness gannon and save the lost princess Zelda", DialogLayout.Bottom)
fBoss = 0
LifeBreak = 0
game.onUpdateInterval(5000, function on_update_interval() {
    
    Link.setImage(img`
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
        `)
    Attack = 0
    Bb = 0
    Link.setKind(SpriteKind.Player)
})
game.onUpdateInterval(2000, function on_update_interval2() {
    
    if (end == 1) {
        Manifestations = sprites.create(img`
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
                `, SpriteKind.Enemy)
        tiles.placeOnTile(Manifestations, tiles.getTileLocation(randint(1, 18), randint(1, 18)))
        Manifestations.follow(Link)
    }
    
})
game.onUpdateInterval(1000, function on_update_interval3() {
    if (LifeBreak == 0) {
        if (info.life() > 37) {
            info.setLife(36)
        }
        
    }
    
})
forever(function on_forever() {
    if (saveZelda > 0) {
        if (dungeon > 5) {
            if (MasterSword > 0) {
                if (LifeBreak == 1) {
                    game.showLongText("100% completion ", DialogLayout.Bottom)
                    game.over(true)
                }
                
            }
            
        }
        
    }
    
})
game.onUpdateInterval(20000, function on_update_interval4() {
    spawnEnemy()
})
game.onUpdateInterval(10000, function on_update_interval5() {
    
})
