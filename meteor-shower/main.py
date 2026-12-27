import pygame  # 화면 그리기 및 애니메이션 구현
import random  # 별의 위치를 무작위로 생성
import math  # 별의 밝기를 변화시키는 sin 함수 사용

# Pygame 기능 초기화
pygame.init()

# 가로 560px, 세로 640px 크기의 창 생성
screen = pygame.display.set_mode((560, 640))

# 창 제목 설정
pygame.display.set_caption('Meteor Shower')

# 하늘의 시작, 중간, 끝 색상
night = pygame.Color(5, 7, 29)
blue = pygame.Color(22, 42, 92)
sunset = pygame.Color(235, 157, 134)

background = pygame.Surface((560, 640))

# 배경 색상 칠하기
# 위에서 아래로 한 줄씩 색상을 바꿔 그리기
for y in range(640):
    if y < 244:
        color = night.lerp(blue, y / 244)
    else:
        color = blue.lerp(sunset, min((y - 244) / 192, 1))

    pygame.draw.line(background, color, (0, y), (560, y))

# 별 만들기
# 별 300개의 좌표를 무작위로 생성
stars = []
for i in range(300):
    x = random.randint(0, 559)
    y = random.randint(0, 380)

    # 별마다 반짝이는 타이밍을 다르게 설정
    phase = random.uniform(0, 2 * math.pi)
    stars.append((x, y, phase))

# 호수 물결 만들기
# 호수 위 물결의 위치와 길이 생성
waves = []
for i in range(170):
    x = random.randint(0, 559)
    y = random.randint(452, 580)
    length = random.randint(4, 30)
    phase = random.uniform(0, 2 * math.pi)
    waves.append((x, y, length, phase))

# 언덕 만들기
# 언덕의 윗부분 좌표
hill = [(0, 614), (44, 596), (94, 584), (156, 582),
        (224, 574), (290, 550), (338, 534), (390, 522),
        (434, 506), (484, 498), (560, 484)]

# 풀 만들기
# 언덕 경사를 따라 풀의 위치 생성
grass = []
for i in range(len(hill) - 1):
    x1, y1 = hill[i]
    x2, y2 = hill[i + 1]

    for j in range(30):
        x = random.randint(x1, x2)
        y = int(y1 + (y2 - y1) * (x - x1) / (x2 - x1))
        y += random.randint(0, 12)
        height = random.randint(4, 20)
        grass.append((x, y, height))

# 사람 만들기
def draw_person(screen, t):
    # 인물의 기준 위치
    ox, oy = 412, 518

    # 바람에 따라 흔들리는 정도 계산
    w = int(2 * math.sin(t * 2.2))

    # 인물 기준 좌표를 실제 화면 좌표로 변환
    def p(points):
        return [(ox + x * 2, oy + y * 2) for x, y in points]

    # 신발
    pygame.draw.polygon(screen, (6, 10, 19),
                        p([(-27, 1), (-24, -2), (-16, -2),
                           (-12, 0), (-11, 4), (-27, 4)]))

    # 구부린 다리
    pygame.draw.polygon(screen, (10, 17, 32),
                        p([(-16, -3), (-24, -20), (-22, -27),
                           (-17, -29), (-11, -25), (-5, -12),
                           (4, -7), (6, 0), (-9, 1)]))

    # 몸통과 외투
    pygame.draw.polygon(screen, (25, 27, 44),
                        p([(-3, -45), (6, -47), (12, -40),
                           (14, -24), (11, -10), (2, -8),
                           (-7, -15), (-9, -29)]))

    # 팔
    pygame.draw.polygon(screen, (31, 34, 52),
                        p([(-7, -40), (-14, -28), (-20, -23),
                           (-17, -20), (-10, -25), (-3, -33)]))

    # 손과 목
    skin = (116, 75, 97)
    pygame.draw.polygon(screen, skin,
                        p([(-20, -24), (-23, -22), (-23, -20),
                           (-18, -20), (-16, -23)]))
    pygame.draw.polygon(screen, skin,
                        p([(-2, -48), (-4, -42), (3, -39),
                           (7, -44), (6, -50)]))

    # 얼굴과 왼쪽으로 향한 코
    pygame.draw.ellipse(screen, skin, (ox - 20, oy - 130, 36, 38))
    pygame.draw.polygon(screen, skin,
                        p([(-8, -60), (-14, -56), (-10, -54),
                           (-10, -51), (-5, -48), (1, -48)]))

    # 긴 머리카락
    pygame.draw.polygon(screen, (11, 11, 28),
                        p([(-10, -63), (-6, -69), (1, -70),
                           (8, -67), (12, -62), (13, -51),
                           (17 + w, -41), (11, -36), (3, -39),
                           (-1, -46), (-2, -56), (-8, -58)]))

    # 붉은 목도리
    scarf = (102, 41, 68)
    pygame.draw.polygon(screen, scarf,
                        p([(-5, -45), (5, -44), (9, -40),
                           (6, -36), (-2, -39), (-7, -41)]))

    # 바람에 따라 움직이는 목도리 끝부분
    pygame.draw.polygon(screen, scarf,
                        p([(6, -42), (14, -42), (20, -39 + w),
                           (29, -40 + w), (27, -35 + w),
                           (18, -34 + w), (9, -38)]))

    # 머리카락과 외투의 밝은 윤곽선
    pygame.draw.lines(screen, (33, 40, 67), False,
                      p([(-8, -66), (-1, -69), (7, -66), (11, -61)]), 2)
    pygame.draw.lines(screen, (33, 40, 67), False,
                      p([(6, -46), (11, -40), (13, -26), (10, -11)]), 2)

# 유성우 만들기
# 유성마다 시작 시간, 지속 시간, 시작 x, y, 이동 거리를 설정
meteors = [
    (0.3, 1.2, 150, 25, 100),
    (0.8, 1.5, 310, 45, 130),
    (1.2, 1.4, 510, 85, 140),
    (1.5, 1.5, 240, 125, 120),
    (1.8, 1.4, 430, 170, 130),
    (2.1, 1.5, 540, 30, 150),
    (2.5, 1.3, 170, 190, 100),
    (3.4, 1.4, 460, 60, 120),
    (4.2, 1.2, 280, 90, 100)
]

# 유성의 투명한 꼬리를 그릴 별도 화면
meteor_layer = pygame.Surface((560, 640), pygame.SRCALPHA)

# 혜성 주변에 퍼지는 빛을 미리 생성
comet_halo = pygame.Surface((320, 320), pygame.SRCALPHA)

# 혜성 근처 빛 효과 만들기
# 바깥은 투명하고 중심으로 갈수록 밝아지는 원
for radius in range(160, 0, -2):
    alpha = int(65 * (1 - radius / 160) ** 2)
    pygame.draw.circle(comet_halo, (130, 150, 255, alpha),
                       (160, 160), radius)


# 만든 것들을 화면에 반영
# 프로그램 실행 상태
running = True
clock = pygame.time.Clock()

while running:
    # 창에서 발생한 이벤트 확인
    for event in pygame.event.get():
        # 창 닫기 버튼을 누르면 반복문 종료
        if event.type == pygame.QUIT:
            running = False

    # 만들어 둔 배경을 화면에 표시
    screen.blit(background, (0, 0))

    # 실행 후 흐른 시간(초)
    t = pygame.time.get_ticks() / 1000

    # 큰 혜성의 위치와 밝기를 계산
    comet_progress = (t % 6 - 0.6) / 3.8
    comet_glow = 0
    comet_x = 600 - 470 * comet_progress
    comet_y = 10 + 258 * comet_progress

    # 혜성이 지나갈 때 하늘을 밝힘
    if 0 < comet_progress < 1:
        comet_glow = math.sin(comet_progress * math.pi)
        comet_halo.set_alpha(int(255 * comet_glow))
        screen.blit(comet_halo, (int(comet_x) - 160, int(comet_y) - 160))

    # 저장한 좌표에 별 그리기
    for x, y, phase in stars:
        # 일반 별은 은은하게 반짝임
        brightness = int(155 + 45 * math.sin(t * 1.5 + phase))

        # 일부 별은 밝기 변화 폭을 크게 설정
        if x % 15 == 0:
            brightness = int(150 + 105 * math.sin(t * 1.8 + phase))

        color = (brightness, brightness, brightness)
        pygame.draw.circle(screen, color, (x, y), 1)

        # 밝아질수록 십자 모양의 크기가 커짐
        if x % 15 == 0 and brightness > 215:
            size = 2 + (brightness - 215) // 15
            pygame.draw.line(screen, color, (x - size, y), (x + size, y))
            pygame.draw.line(screen, color, (x, y - size), (x, y + size))

    # 6초마다 유성우 반복
    meteor_time = t % 6
    meteor_layer.fill((0, 0, 0, 0))

    for start, duration, x, y, distance in meteors:
        progress = (meteor_time - start) / duration

        if 0 < progress < 1:
            # 왼쪽 아래로 이동하는 유성
            px = x - distance * progress
            py = y + distance * progress * 0.55
            glow = math.sin(progress * math.pi)

            # 머리에 가까울수록 선명한 꼬리
            for j in range(65, 0, -1):
                alpha = int(230 * (1 - j / 65) * glow)
                tx = px + j
                ty = py - j * 0.55
                pygame.draw.line(meteor_layer, (220, 205, 255, alpha),
                                 (tx, ty), (tx - 1, ty + 1), 2)

            pygame.draw.circle(meteor_layer, (255, 245, 235, int(255 * glow)),
                               (int(px), int(py)), 2)

    # 큰 혜성의 이동 시간 계산
    progress = (meteor_time - 0.6) / 3.8

    if 0 < progress < 1:
        px = 600 - 470 * progress
        py = 10 + 258 * progress
        glow = math.sin(progress * math.pi)

        # 혜성 주변의 은은한 빛
        for j in range(220, 0, -1):
            fade = (1 - j / 220) * glow
            tx = px + j
            ty = py - j * 0.55
            pygame.draw.line(meteor_layer,
                             (151, 120, 230, int(45 * fade)),
                             (tx, ty), (tx - 1, ty + 1), 10)

        # 하늘색, 분홍색, 노란색 꼬리를 겹쳐 그리기
        for j in range(220, 0, -1):
            fade = (1 - j / 220) * glow
            tx = px + j
            ty = py - j * 0.55
            alpha = int(255 * fade)

            pygame.draw.line(meteor_layer, (148, 225, 253, alpha),
                             (tx, ty - 2), (tx - 1, ty - 1), 2)
            pygame.draw.line(meteor_layer, (245, 147, 213, alpha),
                             (tx, ty + 2), (tx - 1, ty + 3), 2)
            pygame.draw.line(meteor_layer, (255, 231, 183, alpha),
                             (tx, ty), (tx - 1, ty + 1), 2)

        # 혜성의 밝은 중심
        pygame.draw.circle(meteor_layer, (255, 248, 225, int(255 * glow)),
                           (int(px), int(py)), 4)


    screen.blit(meteor_layer, (0, 0))

    # 멀리 있는 산의 봉우리 좌표
    far_mountain = [(0, 428), (34, 402), (58, 412), (88, 376),
                    (128, 412), (178, 398), (216, 426), (258, 392),
                    (282, 408), (316, 372), (358, 408), (380, 400),
                    (424, 426), (458, 396), (494, 414), (560, 382),
                    (560, 640), (0, 640)]

    # 가까이 있는 산의 봉우리 좌표
    near_mountain = [(0, 444), (40, 426), (78, 432), (120, 410),
                     (158, 424), (200, 430), (240, 450), (300, 434),
                     (346, 448), (402, 426), (444, 442), (494, 424),
                     (560, 416), (560, 640), (0, 640)]

    # 먼 산부터 그린 뒤 가까운 산을 덮어 그리기
    pygame.draw.polygon(screen, (36, 35, 70), far_mountain)
    pygame.draw.polygon(screen, (17, 24, 50), near_mountain)

    # 호수 배경을 위에서 아래로 어둡게 그리기
    for y in range(452, 640):
        color = pygame.Color(52, 48, 80).lerp(
            pygame.Color(7, 17, 36), (y - 452) / 188)
        pygame.draw.line(screen, color, (0, y), (560, y))

    # 물결의 밝기를 시간에 따라 변화시킴
    for x, y, length, phase in waves:
        brightness = int(45 + 15 * math.sin(t * 2 + phase))

        # 혜성과 가까운 물결일수록 더 밝게 반사
        reflection = comet_glow * max(0, 1 - abs(x + length / 2 - comet_x) / 100)
        color = (brightness + int(65 * reflection),
                 brightness + 8 + int(54 * reflection),
                 brightness + 35 + int(72 * reflection))

        pygame.draw.line(screen, color, (x, y), (x + length, y))

    # 호수에 비친 혜성의 반사광
    if comet_glow > 0:
        for j in range(18):
            y = 458 + j * 6
            x = int(comet_x + 6 * math.sin(t * 2 + j))
            length = 6 + j

            color = (int(65 + 70 * comet_glow),
                     int(66 + 75 * comet_glow),
                     int(100 + 85 * comet_glow))

            pygame.draw.line(screen, color,
                             (x - length, y), (x + length, y))

    # 언덕의 내부를 어두운 색으로 채움
    pygame.draw.polygon(screen, (7, 13, 24),
                        hill + [(560, 640), (0, 640)])

    # 바람에 흔들리는 풀 그리기
    for x, y, height in grass:
        sway = int(5 * math.sin(t * 1.9 + x * 0.16))
        pygame.draw.line(screen, (20, 38, 62),
                         (x, y), (x + sway, y - height))

    # 혜성의 빛에 따라 인물 뒤로 길어지는 그림자
    shadow_width = int(80 + 40 * comet_glow)
    pygame.draw.ellipse(screen, (3, 6, 13),
                        (380, 522, shadow_width, 12))

    # 인물 그리기
    draw_person(screen, t)

    # 그려진 화면을 실제 창에 반영
    pygame.display.flip()

    # 초당 최대 60번 화면 갱신
    clock.tick(60)

# Pygame 종료
pygame.quit()
