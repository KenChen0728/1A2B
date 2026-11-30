import json
D=json.load(open('bossd48.json')); v=D['tycoon']; R=[list(r) for r in v['rows']]
# 設定稿錯誤：雪茄浮在臉旁邊 → 拿掉原本的雪茄，補回臉頰；新雪茄咬在左嘴角
for y in range(32,39):
    for x in range(2,14):
        if x<=4: R[y][x]='X'
        elif R[y][x]!='.' : R[y][x]='b'
for x in range(9,17): R[35][x]='X'; R[38][x]='X'
R[36][8]='X'; R[37][8]='X'
for x in range(9,18):
    R[36][x]='h' if x==9 else 'q' if x==15 else 't'
    R[37][x]='h' if x==9 else 'q' if x==15 else 'f'
v['rows']=[''.join(r) for r in R]
json.dump(D,open('bossd48.json','w'))
