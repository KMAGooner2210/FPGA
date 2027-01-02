#!/usr/bin/env python3
"""Hinh cua chuong 1. Chay: python3 ve_hinh_c01.py"""
from math import sin, cos, pi
from ve_hinh import *
GX = '#eceff1'
# Ty le chung: 3,3 V o y=35, 0 V o y=233
Y = lambda v: round(233 - 60*v, 1)

f = Fig('muc_logic', 760, 290, 'Hai mức logic của đầu vào LVCMOS33')
f.box(90, Y(3.3), 470, Y(2)-Y(3.3), '', FG, r=0)
f.box(90, Y(2), 470, Y(.8)-Y(2), '', GX, r=0)
f.box(90, Y(.8), 470, Y(0)-Y(.8), '', FR, r=0)
f.text(575, Y(2.65), 'vùng logic 1', 'start', bold=True)
f.text(575, Y(1.4), 'vùng không xác định', 'start', 14, GRAY)
f.text(575, Y(.4), 'vùng logic 0', 'start', bold=True)
for v, t in ((3.3, '3,3 V'), (2, '2,0 V'), (.8, '0,8 V'), (0, '0 V')): f.text(80, Y(v), t, 'end', 14)
pts = [(95,.15),(115,.3),(135,.08),(155,.6),(175,.2),(200,.25),(212,3.1),(232,2.95),(252,3.2),(272,2.5),(292,3.1),(325,3.0),(337,.2),(360,.35),(382,.1),(405,.45),(435,.2),(447,3.1),(470,2.9),(495,3.2),(520,2.8),(555,3.1)]
f.line(*[(x, Y(v)) for x, v in pts], color=BLUE, w=2.2)
f.text(80, 262, 'bit đọc được', 'end', 12, GRAY)
for x, t in ((148,'0'),(268,'1'),(385,'0'),(502,'1')): f.text(x, 262, t, bold=True)
f.save()

f = Fig('bien_chong_nhieu', 760, 290, 'Biên chống nhiễu của LVCMOS33')
f.text(190, 15, 'đầu ra bảo đảm phát', bold=True, size=14); f.text(560, 15, 'đầu vào bảo đảm hiểu', bold=True, size=14)
f.box(110, Y(3.3), 160, Y(2.9)-Y(3.3), 'mức 1', FG, r=0); f.box(110, Y(.4), 160, Y(0)-Y(.4), 'mức 0', FR, r=0)
f.box(480, Y(3.3), 160, Y(2)-Y(3.3), 'mức 1', FG, r=0); f.box(480, Y(2), 160, Y(.8)-Y(2), 'không xác định', GX, 14, 0)
f.box(480, Y(.8), 160, Y(0)-Y(.8), 'mức 0', FR, r=0)
f.text(100, Y(2.9), '2,9 V', 'end', 14); f.text(100, Y(.4), '0,4 V', 'end', 14)
f.text(650, Y(2), '2,0 V', 'start', 14); f.text(650, Y(.8), '0,8 V', 'start', 14)
for a, b, t, n in ((2.9, 2, '0,9 V', 'biên mức 1'), (.8, .4, '0,4 V', 'biên mức 0')):
    if n == 'biên mức 1': f.line((270, Y(a)), (480, Y(a)), dash=True, color=GRAY, w=1.3); f.line((305, Y(b)), (480, Y(b)), dash=True, color=GRAY, w=1.3)
    else: f.line((305, Y(a)), (480, Y(a)), dash=True, color=GRAY, w=1.3); f.line((270, Y(b)), (480, Y(b)), dash=True, color=GRAY, w=1.3)
    f.line((320, Y(a)), (320, Y(b)), both=True, color=BLUE)
    f.text(331, Y((a+b)/2), f'{n}: {t}', 'start', 13, BLUE)
f.text(190, 262, 'dây nối mang theo nhiễu từ trái sang phải', 'start', 13, GRAY)
f.save()

# nhom bit --------------------------------------------------------------
f = Fig('nhom_bit', 720, 210, 'Vị trí bit, nibble và byte')
b = '11010110'
for i in range(8): f.text(112+62*i, 28, str(7-i), size=13, fill=GRAY)
f.text(20, 28, 'vị trí', 'start', 13, GRAY)
f.cells(81, 45, 62, 46, b, [FB]*4+[FY]*4, 20)
f.text(112, 110, 'MSB', bold=True, fill=RED); f.text(546, 110, 'LSB', bold=True, fill=RED)
f.dim(81, 329, 138, 'nibble cao', ty=16); f.dim(329, 577, 138, 'nibble thấp', ty=16)
f.dim(81, 577, 180, 'byte [7:0]', ty=16, color=INK)
f.save()

# trong so --------------------------------------------------------------
f = Fig('trong_so', 720, 215, 'Trọng số của các bit')
ws = [128, 64, 32, 16, 8, 4, 2, 1]
for y, t in ((25, 'trọng số'), (72, 'bit'), (135, 'đóng góp')): f.text(15, y, t, 'start', 14, bold=True)
for i, (w, v) in enumerate(zip(ws, b)):
    x = 105 + 72*i; on = v == '1'
    f.text(x+36, 25, str(w)); f.box(x, 50, 72, 44, v, FG if on else '#eceff1', 20, 0)
    if on: f.line((x+36, 94), (x+36, 120), arrow=True, color=GREEN); f.text(x+36, 135, str(w), bold=True, fill=GREEN)
    else: f.text(x+36, 135, '0', fill=GRAY)
f.text(393, 185, '128 + 64 + 16 + 4 + 2 = 214', size=17, bold=True)
f.save()


# nhom bit la bo day ------------------------------------------------------
f = Fig('day_song_song', 760, 300, 'Nhóm 8 bit là 8 dây')
f.box(20, 30, 100, 235, 'mạch\ngửi'); f.box(330, 30, 100, 235, 'mạch\nnhận', FG)
for i, v in enumerate('11010110'):
    y = 48 + 28*i
    f.line((120, y), (330, y), arrow=True, color=BLUE if v == '1' else GRAY)
    f.text(150, y - 9, f'bit {7-i}', size=11, fill=GRAY); f.text(225, y - 10, v, size=14, bold=True, fill=BLUE if v == '1' else INK)
f.text(225, 285, 'vẽ đủ 8 dây', size=13, fill=GRAY)
f.box(490, 110, 80, 75, 'mạch\ngửi'); f.box(670, 110, 80, 75, 'mạch\nnhận', FG)
f.line((570, 148), (670, 148), arrow=True, w=3); f.line((611, 160), (625, 136), w=2); f.text(618, 122, '8', bold=True)
f.text(620, 285, 'vẽ gọn', size=13, fill=GRAY)
f.save()

f = Fig('chia_lien_tiep', 760, 190, 'Đổi 214 sang nhị phân bằng phép chia liên tiếp cho 2')
v = 214
for i in range(9):
    x = 15 + 84*i
    f.box(x, 30, 52, 38, str(v), FB)
    if i < 8:
        f.line((x+52, 49), (x+84, 49), arrow=True); f.text(x+68, 36, '÷2', size=11, fill=GRAY)
        f.line((x+26, 68), (x+26, 98), arrow=True, color=RED); f.box(x+8, 98, 36, 32, str(v % 2), FR); v //= 2
f.text(41, 146, 'LSB', size=13, bold=True, fill=RED); f.text(629, 146, 'MSB', size=13, bold=True, fill=RED)
f.line((600, 168), (70, 168), arrow=True, color=BLUE); f.text(660, 168, 'chiều đọc', size=13, fill=BLUE)
f.text(690, 114, 'số dư', size=13, fill=RED)
f.save()

f = Fig('nhi_phan_hex', 640, 180, 'Quan hệ giữa nhóm 4 bit và chữ số hex')
f.cells(30, 25, 40, 40, '1011', FB, 18); f.cells(240, 25, 40, 40, '0011', FY, 18); f.cells(450, 25, 40, 40, '1110', FG, 18)
for x, n, h, c in ((110, 11, 'B', FB), (320, 3, '3', FY), (530, 14, 'E', FG)):
    f.line((x, 68), (x, 112), both=True); f.text(x+12, 90, f'= {n}', 'start', 13, GRAY); f.box(x-30, 114, 60, 44, h, c, 22)
f.save()

f = Fig('vong_bu2', 560, 500, 'Vòng số 4 bit')
CX, CY = 280, 250
f.add(f'<circle cx="{CX}" cy="{CY}" r="170" fill="none" stroke="{GRAY}" stroke-width="1.5"/>')
for v in range(16):
    a = 2*pi*v/16; neg = v > 7
    x, y = CX + 170*sin(a), CY - 170*cos(a)
    f.box(x-27, y-14, 54, 28, format(v, '04b'), FR if neg else FG, 14)
    f.text(CX + 219*sin(a), CY - 212*cos(a), f'{v-16 if neg else v:+d}'.replace('-', '−').replace('+0', '0'), bold=True, fill=RED if neg else INK)
    f.text(CX + 125*sin(a), CY - 130*cos(a), str(v), size=13, fill=GRAY)
a = 2*pi*7.5/16
f.line((CX+100*sin(a), CY-100*cos(a)), (CX+225*sin(a), CY-225*cos(a)), dash=True, color=RED, w=2)
f.text(CX, CY-28, 'ngoài: bù 2', bold=True, size=14); f.text(CX, CY-5, 'trong: không dấu', size=13, fill=GRAY)
f.text(CX, CY+30, 'chỗ ngắt: +7 → −8', size=13, fill=RED)
f.save()

f = Fig('hai_cach_hieu', 760, 215, 'Hai cách hiểu cùng một mẫu 8 bit')
f.box(150, 20, 290, 50, '', FG); f.box(440, 20, 290, 50, '', FR)
for y, t in ((45, 'Mẫu bit'), (105, 'Không dấu'), (150, 'Bù 2')): f.text(20, y, t, 'start', bold=True)
for x, a, p, u, b in ((160, 'start', '0000_0000', '0', '0'), (430, 'end', '0111_1111', '127', '+127'),
                      (450, 'start', '1000_0000', '128', '−128'), (720, 'end', '1111_1111', '255', '−1')):
    f.text(x, 45, p, a); f.text(x, 105, u, a); f.text(x, 150, b, a, fill=RED if '−' in b else INK, bold='−' in b)
for x in (295, 585):
    for y in (45, 105, 150): f.text(x, y, '…')
f.line((440, 78), (440, 172), dash=True, color=GRAY)
f.text(295, 192, 'MSB = 0: hai cách hiểu trùng nhau', size=13, fill=GRAY)
f.text(585, 192, 'MSB = 1: hai cách hiểu lệch nhau 256', size=13, fill=GRAY)
f.save()

f = Fig('cong_tung_cot', 640, 260, 'Cộng nhị phân theo từng cột')
A, B = 0b01100100, 0b00110010; car = [0]
for i in range(8): car.append(((A >> i & 1) + (B >> i & 1) + car[i]) >> 1)
for y, t in ((30, 'nhớ vào'), (85, 'A = 100'), (135, 'B = 50'), (205, 'tổng')): f.text(20, y, t, 'start', 14, bold=True)
for i in range(8):
    x = 560 - 60*i
    f.text(x, 30, str(car[i]), fill=RED if car[i] else GRAY, bold=bool(car[i]))
    f.text(x, 85, str(A >> i & 1), size=20); f.text(x, 135, str(B >> i & 1), size=20)
    f.text(x, 205, str((A+B) >> i & 1), size=20, bold=True, fill=BLUE)
    if car[i+1] and i < 7: f.curve(f'M{x-8},{120} C{x-20},{60} {x-35},{70} {x-55},{44}', RED)
f.text(105, 135, '+', size=20); f.line((110, 168), (590, 168))
f.text(350, 243, 'Bit nhớ sinh ra ở một cột được cộng vào cột bên trái', size=13, fill=GRAY)
f.save()

f = Fig('bon_truong_hop_cv', 760, 330, 'Bốn trường hợp của cờ C và cờ V')
D = (('0x10 + 0x20 = 0x30', 0, 0, '16 + 32 = 48, đúng', '16 + 32 = 48, đúng'), ('0xF0 + 0x20 = 0x10', 1, 0, '240 + 32 → 16, sai', '−16 + 32 = 16, đúng'),
     ('0x64 + 0x32 = 0x96', 0, 1, '100 + 50 = 150, đúng', '100 + 50 → −106, sai'), ('0x80 + 0x90 = 0x10', 1, 1, '128 + 144 → 16, sai', '−128 − 112 → 16, sai'))
for k, (t, c, v, u, s_) in enumerate(D):
    x, y = 15 + 370*(k % 2), 10 + 160*(k//2)
    f.box(x, y, 355, 145, '', '#fafbfc'); f.text(x+177, y+24, t, bold=True, size=16)
    f.box(x+95, y+44, 70, 28, f'C = {c}', FR if c else FG, 14); f.box(x+190, y+44, 70, 28, f'V = {v}', FR if v else FG, 14)
    for yy, h, m in ((95, 'không dấu:', u), (121, 'có dấu:', s_)): f.text(x+20, y+yy, h, 'start', 14, GRAY); f.text(x+115, y+yy, m, 'start', 14, RED if 'sai' in m else INK)
f.save()

f = Fig('quay_vong_bao_hoa', 760, 290, 'Kết quả 8 bit có dấu khi tổng thật tăng dần')
for x0, t in ((20, 'a) Quay vòng'), (400, 'b) Bão hòa')):
    f.text(x0+165, 16, t, bold=True)
    f.line((x0+20, 145), (x0+335, 145), arrow=True, color=GRAY); f.text(x0+320, 128, 'tổng thật', size=12, fill=GRAY)
    f.line((x0+175, 262), (x0+175, 34), arrow=True, color=GRAY); f.text(x0+183, 40, 'kết quả', 'start', 12, GRAY)
    for yy, m in ((85, '127'), (205, '−128')): f.line((x0+30, yy), (x0+320, yy), dash=True, color=GRAY, w=1); f.text(x0+28, yy, m, 'end', 12)
x0 = 20
f.line((x0+55, 145), (x0+115, 85), color=BLUE, w=2.6); f.line((x0+115, 85), (x0+115, 205), dash=True, color=RED); f.line((x0+115, 205), (x0+235, 85), color=BLUE, w=2.6); f.line((x0+235, 85), (x0+235, 205), dash=True, color=RED); f.line((x0+235, 205), (x0+295, 145), color=BLUE, w=2.6)
x0 = 400
f.line((x0+45, 205), (x0+115, 205), (x0+235, 85), (x0+315, 85), color=BLUE, w=2.6)
f.text(185, 280, 'vượt 127 thì nhảy về −128', size=13, fill=RED); f.text(565, 280, 'giữ ở giá trị biên', size=13, fill=GREEN)
f.save()

f = Fig('mo_rong_dau', 760, 250, 'Mở rộng bằng 0 và mở rộng dấu')
for y, t, p, c, r in ((15, 'a) Không dấu: thêm 0', '0', '#eceff1', '0x00F6 = 246'), (135, 'b) Có dấu: lặp bit dấu', '1', FR, '0xFFF6 = −10')):
    f.text(20, y+10, t, 'start', bold=True)
    f.cells(20, y+40, 36, 36, p*8, c); f.cells(308, y+40, 36, 36, '11110110', [FY]+[FB]*7)
    f.text(608, y+58, r, 'start', 14, bold=True)
f.curve('M326,175 C326,150 180,150 166,172', RED); f.text(250, 145, 'bit dấu', 'start', 12, RED)
f.text(452, 236, 'mẫu gốc 0xF6', size=13, fill=GRAY); f.text(164, 236, 'phần thêm vào', size=13, fill=GRAY)
f.save()

# ===== Bài 1.2 =====
f = Fig('xung_nhieu', 700, 200, 'Xung nhiễu do trễ của cổng NOT')
A = '000011111110000'; N = '111111000000111'; W, X0 = 38, 100
Y = ''.join(str(int(p) & int(q)) for p, q in zip(A, N))
f.box(X0 + W*4, 12, W*2, 150, '', FR, r=0, stroke=FR)
for y, t, s_, c in ((40, 'a', A, INK), (90, 'NOT a', N, INK), (140, 'y', Y, RED)):
    f.text(20, y, t, 'start', bold=True); f.wave(y, X0, W, [int(k) for k in s_], c)
f.text(X0 + W*5, 180, 'trễ của cổng NOT', size=13, fill=RED)
f.save()

f = Fig('cong_logic', 780, 250, 'Ký hiệu các cổng logic')
for k, (g, m) in enumerate((('NOT', 'đảo'), ('AND', 'tất cả'), ('OR', 'ít nhất một'), ('XOR', 'khác nhau'), ('NAND', 'đảo của AND'), ('NOR', 'đảo của OR'), ('XNOR', 'giống nhau'))):
    x, y = 45 + 195*(k % 4) + (97 if k > 3 else 0), 20 + 120*(k//4)
    if g == 'NOT': f.line((x-25, y+22), (x, y+22))
    else:
        for d in (12, 32): f.line((x-25, y+d), (x+(6 if 'OR' in g else 0) - (8 if g[0] == 'X' else 0), y+d))
    e = f.gate(x, y, g); f.line((e, y+22), (e+25, y+22))
    f.text(x+25, y+64, g, bold=True); f.text(x+25, y+83, m, size=12, fill=GRAY)
f.save()

f = Fig('mach_bieu_quyet', 620, 260, 'Mạch biểu quyết hai trên ba')
Y = {'a': 34, 'b': 114, 'c': 214}; X = {'a': 80, 'b': 110, 'c': 140}
for n in 'abc': f.text(25, Y[n], n, bold=True)
G = ((22, 'a', 'b'), (102, 'b', 'c'), (182, 'a', 'c'))
use = {'a': [34, 194], 'b': [54, 114], 'c': [134, 214]}
for n in 'abc':
    f.line((36, Y[n]), (X[n], Y[n])); ys = use[n] + [Y[n]]
    f.line((X[n], min(ys)), (X[n], max(ys)))
    for yy in use[n]: f.line((X[n], yy), (220, yy)); f.dot(X[n], yy)
for i, (y, p, q) in enumerate(G):
    e = f.gate(220, y, 'AND'); f.text(300, y+8, f'{p}·{q}', size=13)
    ty = 104 + 20*i; f.line((e, y+22), (330, y+22), (330, ty), (392 if i != 1 else 395, ty)) if i != 1 else f.line((e, y+22), (395, y+22))
f.box(388, 90, 74, 68, 'OR', FG); f.line((462, 124), (530, 124), arrow=True); f.text(545, 124, 'y', bold=True)
f.save()

def kmap(f, x, y, rows, cols, vals, corner, w=70, h=48):
    f.text(x-8, y-14, corner, 'end', 14, bold=True)
    for j, c in enumerate(cols): f.text(x+w*(j+.5), y-14, c, size=14, bold=True)
    for i, r in enumerate(rows):
        f.text(x-14, y+h*(i+.5), r, 'end', 14, bold=True)
        f.cells(x, y+h*i, w, h, vals[i], ['#ffffff' if v == '0' else '#eceff1' if v == 'X' else FY for v in vals[i]], 17)
C4 = ('00', '01', '11', '10')
f = Fig('karnaugh_3', 560, 190, 'Bìa Karnaugh ba biến')
kmap(f, 110, 50, '01', C4, ('0110', '0111'), 'a \\ bc')
f.group(184, 54, 132, 88, BLUE); f.group(254, 102, 132, 40, RED)
f.text(420, 74, 'nhóm 4 ô: c', 'start', 14, BLUE, True); f.text(420, 122, 'nhóm 2 ô: a·b', 'start', 14, RED, True)
f.text(250, 170, 'f = c + a·b', bold=True)
f.save()

f = Fig('karnaugh_4', 600, 290, 'Bìa Karnaugh bốn biến có ô tùy chọn')
kmap(f, 110, 50, C4, C4, ('0000', '0111', 'XXXX', '11XX'), 'ab \\ cd')
f.group(113, 150, 274, 90, GREEN); f.group(184, 102, 132, 88, BLUE); f.group(254, 106, 132, 80, RED)
for y, t, c in ((120, 'nhóm 4 ô: b·d', BLUE), (155, 'nhóm 4 ô: b·c', RED), (190, 'nhóm 8 ô: a', GREEN)): f.text(420, y, t, 'start', 14, c, True)
f.text(250, 268, 'g = a + b·d + b·c', bold=True)
f.save()

f = Fig('mux', 740, 270, 'Mux 2:1 và mux 4:1 ghép từ ba mux 2:1')
f.mux(90, 60, 50, 110)
for y, t in ((87, 'a'), (142, 'b')): f.line((45, y), (90, y), arrow=True); f.text(32, y, t)
f.line((115, 205), (115, 162), arrow=True, color=BLUE); f.text(115, 218, 's', fill=BLUE); f.line((140, 115), (185, 115), arrow=True); f.text(198, 115, 'y')
f.text(115, 250, 'a) Mux 2:1', bold=True)
for y, p in ((15, ('d_{0}', 'd_{1}')), (125, ('d_{2}', 'd_{3}'))):
    f.mux(360, y, 45, 90)
    for k, t in enumerate(p): f.line((315, y+22+45*k), (360, y+22+45*k), arrow=True); f.text(298, y+22+45*k, t)
f.mux(540, 60, 50, 110)
f.line((405, 60), (470, 60), (470, 87), (540, 87), arrow=True); f.line((405, 170), (470, 170), (470, 142), (540, 142), arrow=True)
f.line((382, 226), (382, 208), arrow=True, color=BLUE); f.text(382, 236, 's_{0}', fill=BLUE); f.line((430, 218), (382, 218), color=BLUE) ; f.line((430, 218), (430, 112), (382, 112), (382, 98), arrow=True, color=BLUE)
f.line((565, 205), (565, 162), arrow=True, color=BLUE); f.text(565, 218, 's_{1}', fill=BLUE); f.line((590, 115), (650, 115), arrow=True); f.text(664, 115, 'y')
f.text(520, 255, 'b) Mux 4:1', bold=True)
f.save()

f = Fig('decoder', 520, 220, 'Decoder 2 bit với mã 10')
f.box(170, 20, 120, 170, 'decoder\n2 → 4', FG)
for y, t, v in ((70, 's_{1}', 1), (140, 's_{0}', 0)): f.line((90, y), (170, y), arrow=True, color=RED if v else INK); f.text(60, y, f'{t} = {v}')
for i in range(4):
    y = 42 + 42*i; on = i == 2
    f.line((290, y), (360, y), arrow=True, color=RED if on else GRAY); f.text(372, y, f'y_{{{i}}} = {int(on)}', 'start', bold=on, fill=RED if on else GRAY)
f.save()

f = Fig('so_sanh_bang', 560, 300, 'Bộ so sánh bằng 4 bit')
for i in range(4):
    y = 12 + 70*i
    for d, n in ((12, 'a'), (32, 'b')): f.line((90, y+d), (152, y+d)); f.text(72, y+d, f'{n}_{{{i}}}', size=14)
    e = f.gate(156, y, 'XNOR'); ty = 106 + 22*i
    v = 290 - 16*min(i, 3-i); f.line((e, y+22), (v, y+22), (v, ty), (360, ty))
f.box(360, 92, 70, 92, 'AND', FB); f.line((430, 138), (490, 138), arrow=True); f.text(510, 138, 'eq', bold=True)
f.save()

f = Fig('bo_cong_day_du', 680, 270, 'Cấu tạo bộ cộng đầy đủ')
for y, t in ((42, 'a'), (62, 'b'), (110, 'c_{vào}')): f.text(35, y, t, bold=True)
f.line((55, 42), (166, 42)); f.line((55, 62), (166, 62)); e = f.gate(170, 30, 'XOR', FY)
f.line((e, 52), (386, 52)); f.text(262, 38, 'a ⊕ b', size=13, fill=GRAY)
f.line((65, 110), (340, 110), (340, 72), (386, 72)); e = f.gate(390, 40, 'XOR', FY); f.line((e, 62), (600, 62), arrow=True); f.text(618, 62, 's', bold=True)
f.dot(300, 52); f.line((300, 52), (300, 142), (390, 142)); f.dot(320, 110); f.line((320, 110), (320, 162), (390, 162)); f.gate(390, 130, 'AND')
f.dot(110, 42); f.line((110, 42), (110, 232), (390, 232)); f.dot(130, 62); f.line((130, 62), (130, 212), (390, 212)); f.gate(390, 200, 'AND')
f.line((440, 152), (480, 152), (480, 177), (516, 177)); f.line((440, 222), (480, 222), (480, 197), (516, 197))
e = f.gate(510, 165, 'OR', FG); f.line((e, 187), (600, 187), arrow=True); f.text(625, 187, 'c_{ra}', bold=True)
f.save()

def adder(name, sub):
    o = 110 if sub else 0
    f = Fig(name, 790, 215 + o + (55 if sub else 0), 'Bộ cộng/trừ 4 bit' if sub else 'Bộ cộng 4 bit có nhớ lan truyền')
    y = 75 + o
    for i in range(4):
        x = 560 - 150*i
        f.box(x, y, 90, 60, f'FA{i}')
        f.line((x+25, 38), (x+25, y), arrow=True); f.text(x+25, 24, f'a_{{{i}}}')
        if sub:
            f.box(x+45, 95, 50, 34, 'XOR', FY, 13)
            f.line((x+57, 38), (x+57, 95), arrow=True); f.text(x+57, 24, f'b_{{{i}}}')
            f.line((x+83, 62), (x+83, 95), arrow=True, color=BLUE)
            f.line((x+70, 129), (x+70, y), arrow=True)
            if i < 3: f.add(f'<circle cx="{x+83}" cy="62" r="3.8" fill="{BLUE}"/>')
        else:
            f.line((x+65, 38), (x+65, y), arrow=True); f.text(x+65, 24, f'b_{{{i}}}')
        f.line((x+45, y+60), (x+45, y+100), arrow=True); f.text(x+45, y+114, f's_{{{i}}}')
        if i: f.line((x+150, y+30), (x+90, y+30), arrow=True, color=RED); f.text(x+120, y+14, f'c_{{{i}}}', fill=RED)
    f.line((110, y+30), (50, y+30), arrow=True, color=RED); f.text(34, y+30, 'c_{4}', fill=RED)
    if sub:
        f.line((193, 62), (735, 62), color=BLUE); f.text(752, 62, 'M', fill=BLUE, bold=True)
        f.add(f'<circle cx="710" cy="62" r="3.8" fill="{BLUE}"/>')
        f.line((710, 62), (710, y+30), (650, y+30), arrow=True, color=BLUE); f.text(720, y+30, 'c_{0} = M', 'start', 13, BLUE)
        f.text(280, y+162, 'C = c_{4}', bold=True); f.text(500, y+162, 'V = c_{4} XOR c_{3}', bold=True)
    else:
        f.line((710, y+30), (650, y+30), arrow=True, color=RED); f.text(726, y+30, 'c_{0}', fill=RED)
    f.save()
adder('bo_cong_4bit', False); adder('loi_giai_1_2_5', True)
