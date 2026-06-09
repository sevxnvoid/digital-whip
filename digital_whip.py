"""
Digital Whip - Transparent overlay
Left click to beat!
"""

import pygame
import pyautogui
import math
import sys
import ctypes
import win32api
import win32con
import win32gui

pyautogui.PAUSE = 0
pygame.init()

user32 = ctypes.windll.user32
SCREEN_WIDTH = user32.GetSystemMetrics(0)
SCREEN_HEIGHT = user32.GetSystemMetrics(1)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.NOFRAME | pygame.HWSURFACE | pygame.DOUBLEBUF)
hwnd = pygame.display.get_wm_info()["window"]
win32gui.SetWindowLong(hwnd, win32con.GWL_EXSTYLE,
                       win32con.WS_EX_LAYERED | win32con.WS_EX_TRANSPARENT | win32con.WS_EX_TOPMOST)
win32gui.SetLayeredWindowAttributes(hwnd, 0, 0, win32con.LWA_COLORKEY)
win32gui.SetWindowPos(hwnd, win32con.HWND_TOPMOST, 0, 0, 0, 0, win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)

# Colors
BROWN_DARK = (59, 36, 20)
BROWN_MID = (101, 67, 33)
TAN = (180, 130, 70)
CREAM = (210, 180, 140)
GOLD = (212, 175, 55)
BRONZE = (140, 100, 45)
WHITE = (255, 255, 255)
RED = (255, 80, 50)
ORANGE = (255, 150, 50)
TRANSPARENT = (0, 0, 0)

clock = pygame.time.Clock()
FPS = 75

NUM_SEGMENTS = 22
SEGMENT_LENGTH = 9


class Whip:
    def __init__(self):
        self.x = [float(SCREEN_WIDTH // 2)] * NUM_SEGMENTS
        self.y = [float(SCREEN_HEIGHT // 2)] * NUM_SEGMENTS
        self.px = self.x.copy()
        self.py = self.y.copy()
        
        self.beating = False
        self.beat_timer = 0
        self.target = (0, 0)
        
        # Impact animation
        self.impact_timer = 0
        self.impact_pos = (0, 0)
    
    def beat(self, tx, ty):
        self.beating = True
        self.beat_timer = 0
        self.target = (tx, ty)
    
    def update(self, mx, my):
        self.x[0] = float(mx)
        self.y[0] = float(my)
        
        hx, hy = self.x[0], self.y[0]
        
        if self.beating:
            self.beat_timer += 1
            tx, ty = self.target
            
            dx = tx - hx
            dy = ty - hy
            dist = math.sqrt(dx*dx + dy*dy)
            if dist < 1:
                dist = 1
            ndx, ndy = dx/dist, dy/dist
            perpx, perpy = -ndy, ndx
            
            if self.beat_timer <= 5:
                # WINDUP - whip coils back
                prog = self.beat_timer / 5
                for i in range(1, NUM_SEGMENTS):
                    t = i / (NUM_SEGMENTS - 1)
                    # Pull back opposite to target
                    back = 60 * t * prog
                    # Curve to the side
                    side = 80 * math.sin(t * math.pi) * prog
                    
                    gx = hx - ndx * back + perpx * side
                    gy = hy - ndy * back + perpy * side
                    
                    # Quick snap to position
                    self.x[i] = self.x[i] * 0.4 + gx * 0.6
                    self.y[i] = self.y[i] * 0.4 + gy * 0.6
                    self.px[i] = self.x[i]
                    self.py[i] = self.y[i]
            
            elif self.beat_timer <= 10:
                # STRIKE - whip lashes out to target
                prog = (self.beat_timer - 5) / 5
                # Fast ease out
                ease = 1 - (1 - prog) * (1 - prog)
                
                for i in range(1, NUM_SEGMENTS):
                    t = i / (NUM_SEGMENTS - 1)
                    
                    # Tip reaches toward target
                    reach_dist = min(dist * 0.9, NUM_SEGMENTS * SEGMENT_LENGTH * 0.95)
                    reach = reach_dist * t * ease
                    
                    # Whip curves then straightens
                    curve = math.sin(t * math.pi) * 30 * (1 - ease)
                    
                    gx = hx + ndx * reach + perpx * curve
                    gy = hy + ndy * reach + perpy * curve
                    
                    # Faster movement for strike
                    self.x[i] = self.x[i] * 0.25 + gx * 0.75
                    self.y[i] = self.y[i] * 0.25 + gy * 0.75
                    
                    # Give velocity toward target
                    self.px[i] = self.x[i] - ndx * 3 * t
                    self.py[i] = self.y[i] - ndy * 3 * t
                
                # Trigger impact at end of strike
                if self.beat_timer == 10:
                    self.impact_timer = 12
                    self.impact_pos = (self.x[-1], self.y[-1])
            
            elif self.beat_timer <= 20:
                # RECOIL - whip bounces back naturally
                # Just let physics handle it
                pass
            
            else:
                self.beating = False
        
        # Physics
        for i in range(1, NUM_SEGMENTS):
            vx = (self.x[i] - self.px[i]) * 0.92
            vy = (self.y[i] - self.py[i]) * 0.92 + 0.4
            self.px[i] = self.x[i]
            self.py[i] = self.y[i]
            self.x[i] += vx
            self.y[i] += vy
        
        # Constraints
        for _ in range(5):
            for i in range(1, NUM_SEGMENTS):
                ddx = self.x[i] - self.x[i-1]
                ddy = self.y[i] - self.y[i-1]
                d = math.sqrt(ddx*ddx + ddy*ddy)
                if d > SEGMENT_LENGTH:
                    diff = (d - SEGMENT_LENGTH) / d * 0.5
                    self.x[i] -= ddx * diff
                    self.y[i] -= ddy * diff
                    if i > 1:
                        self.x[i-1] += ddx * diff
                        self.y[i-1] += ddy * diff
        
        # Update impact animation
        if self.impact_timer > 0:
            self.impact_timer -= 1
    
    def get_tip_speed(self):
        vx = self.x[-1] - self.px[-1]
        vy = self.y[-1] - self.py[-1]
        return math.sqrt(vx*vx + vy*vy)
    
    def draw(self, surf):
        pts = [(self.x[i], self.y[i]) for i in range(NUM_SEGMENTS)]
        
        # Shadow
        for i in range(NUM_SEGMENTS - 1):
            t = i / NUM_SEGMENTS
            thick = max(1, int(6 * (1 - t * 0.8)))
            pygame.draw.line(surf, (30, 20, 10),
                           (int(pts[i][0]) + 2, int(pts[i][1]) + 2),
                           (int(pts[i+1][0]) + 2, int(pts[i+1][1]) + 2), thick)
        
        # Main whip
        for i in range(NUM_SEGMENTS - 1):
            t = i / NUM_SEGMENTS
            thick = max(2, int(8 * (1 - t * 0.75)))
            
            if i % 2 == 0:
                base = BROWN_MID
            else:
                base = BROWN_DARK
            
            r = int(base[0] + (TAN[0] - base[0]) * t * 0.7)
            g = int(base[1] + (TAN[1] - base[1]) * t * 0.7)
            b = int(base[2] + (TAN[2] - base[2]) * t * 0.7)
            
            pygame.draw.line(surf, (r, g, b),
                           (int(pts[i][0]), int(pts[i][1])),
                           (int(pts[i+1][0]), int(pts[i+1][1])), thick)
            
            if thick > 3:
                pygame.draw.line(surf, (min(255,r+35), min(255,g+30), min(255,b+25)),
                               (int(pts[i][0])-1, int(pts[i][1])-1),
                               (int(pts[i+1][0])-1, int(pts[i+1][1])-1), max(1, thick//4))
        
        # Tip frays
        tip_x, tip_y = pts[-1]
        prev_x, prev_y = pts[-2]
        angle = math.atan2(tip_y - prev_y, tip_x - prev_x)
        for j in range(4):
            a = angle + (j - 1.5) * 0.2
            length = 8 + (j % 2) * 5
            pygame.draw.line(surf, CREAM, (int(tip_x), int(tip_y)), 
                           (int(tip_x + math.cos(a)*length), int(tip_y + math.sin(a)*length)), 2)
        
        # Handle
        hx, hy = int(pts[0][0]), int(pts[0][1])
        ha = math.atan2(pts[1][1] - hy, pts[1][0] - hx) if len(pts) > 1 else 0
        
        for i in range(7):
            dist = 6 + (i/6) * 28
            px = hx - math.cos(ha) * dist
            py = hy - math.sin(ha) * dist
            col = BROWN_DARK if i % 2 == 0 else (70, 45, 25)
            rad = 7 if i % 2 == 0 else 6
            pygame.draw.circle(surf, col, (int(px), int(py)), rad)
        
        # Ferrule
        pygame.draw.circle(surf, (150, 150, 160), (int(hx - math.cos(ha)*3), int(hy - math.sin(ha)*3)), 5)
        
        # Pommel
        px = hx - math.cos(ha) * 40
        py = hy - math.sin(ha) * 40
        pygame.draw.circle(surf, GOLD, (int(px), int(py)), 9)
        pygame.draw.circle(surf, BRONZE, (int(px), int(py)), 6)
        
        # Draw impact effect
        if self.impact_timer > 0:
            ix, iy = self.impact_pos
            frame = 12 - self.impact_timer
            
            # Flash
            if frame < 3:
                pygame.draw.circle(surf, WHITE, (int(ix), int(iy)), 15 - frame * 4)
            
            # Burst lines
            for j in range(6):
                a = j * 1.047 + frame * 0.1
                inner = 5 + frame * 2
                outer = 15 + frame * 5
                pygame.draw.line(surf, ORANGE,
                               (int(ix + math.cos(a)*inner), int(iy + math.sin(a)*inner)),
                               (int(ix + math.cos(a)*outer), int(iy + math.sin(a)*outer)), 2)
            
            # Ring
            if frame > 2:
                pygame.draw.circle(surf, RED, (int(ix), int(iy)), 10 + frame * 4, 2)


def main():
    whip = Whip()
    crack_cooldown = 0
    prev_left = False
    
    print("Digital Whip")
    print("LEFT CLICK = Beat")
    print("Quick flick = Crack (Enter)")
    print("Ctrl+Q = Quit")
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        # Quit check
        if win32api.GetAsyncKeyState(win32con.VK_CONTROL) & 0x8000:
            if win32api.GetAsyncKeyState(ord('Q')) & 0x8000:
                pygame.quit()
                sys.exit()
        
        mx, my = win32api.GetCursorPos()
        
        # LEFT click detection
        left_now = (win32api.GetAsyncKeyState(win32con.VK_LBUTTON) & 0x8000) != 0
        if left_now and not prev_left:
            whip.beat(mx, my)
        prev_left = left_now
        
        whip.update(mx, my)
        
        if crack_cooldown > 0:
            crack_cooldown -= 1
        
        if whip.get_tip_speed() > 28 and crack_cooldown == 0 and not whip.beating:
            crack_cooldown = 20
            pyautogui.press('enter')
        
        screen.fill(TRANSPARENT)
        whip.draw(screen)
        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
