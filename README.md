# 一掌　序章

傳統武俠網頁遊戲，手機**直立**拿著玩。three.js，不用安裝。

試玩：https://gajuioredvmn.github.io/one-palm/

![直立畫面](docs/screens.jpg)

## 這是什麼

阿掌八歲那年撿到半張紙，畫著一隻手掌，不知道真的假的，他就練了十年。
序章從他趴在地上開始，回到十年前，再一路走回那一刻。

## 怎麼玩

打鬥是輪流出手，跟人中之龍 7、8 一樣可以帶伙伴。

| 時候 | 做什麼 |
| --- | --- |
| 開場 | 按住掌，他會一點一點撐起來；放開就趴回去，撐到底才會繼續 |
| 走路 | 左手拖著走（推哪就往哪，推到底是跑），右手拖著看，**兩指捏放可以拉遠到俯視** |
| 輪到阿掌 | 先在圈裡走位（繞到背後更痛），再按住掌，滑動選打哪裡，圈收到底放開 |
| 輪到老賴 | 一樣按住，滑動選搗、橫掃、挑、掃腳 |
| 敵人出手 | 看圈：黃圈按拍，紅圈只能閃 |
| 練功 | 竹叢和木樁旁邊按「練」：打竹子（按住集氣，放開就打）、跟老賴對練、蹲馬步 |
| 裝備 | 左上角的人像隨時點開：換裝備、看掌法、看老賴 |
| 打贏 | 經驗值、升級、銅錢和撿到的東西一次結算，點一下加快 |
| 山路上的山賊 | 看得到人，從背後摸近可以先出掌 |

村子裡還有：砍竹子挑去賣、聽說書的講三十年前那一掌（可以打的水墨畫）、幫阿桃抓雞。

會自動存檔。全程有配音，右上角可以關聲音；講完會自己接下一句，點一下可以跳過。

## 檔案

- `index.html`、`game.js`、`assets/`：遊戲本體。放到任何靜態網站就能玩，直接雙擊打不開
- `dev/js/`：原始碼
  - `game.js` 流程　`story.js` 劇情　`battle.js` 打鬥　`strike.js` 招式　`data.js` 數值　`enc.js` 路上的山賊　`train.js` 練功
  - `hud.js` 介面　`result.js` 戰鬥結算　`gear.js` 裝備　`icons.js` 物品圖　`brush.js` 結尾草書　`face.js` 表情　`char.js` 角色　`pawn.js` 走動　`village.js`、`ridge.js` 場景　`solids.js` 碰撞　`cine.js` 對話分鏡　`drive.js` 走路操作　`fur.js` 打翻的桌凳　`voice.js` 配音　`sound.js` 音效　`music.js` 配樂　`hen.js` 雞
- `dev/tools/`：做角色和自動測試的程式。`full.py` 會自己從頭玩到尾，`camprox.py`、`armclip.py`、`clipw.py`、`prox.py` 量穿模，`icons3d.py`、`ui3d.py`、`bust.py` 做介面上的物品和人像，`legfit.py` 把身形調回真人比例，`solidgen.py` 掃整張地圖補碰撞
- `dev/voice/`：配音的程式（VoxCPM2，在自己電腦上跑，不用錢）。`script.json` 是每一句台詞怎麼唸

本機試玩：

```
python3 -m http.server 8000
```

## 動作來源

走路、站姿、說話時的手勢，一部分改自真人動作資料：

- [100STYLE](https://www.ianxmason.com/100style/)（Ian Mason 等，2022，CC BY 4.0），有改過：重新對到遊戲的骨架、剪接、調整手臂
- [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu/)
