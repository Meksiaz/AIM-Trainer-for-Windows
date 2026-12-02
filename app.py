import random
import sys
import pygame

WIDTH, HEIGHT = 960, 600
DURATION_MS = 30_000
BG = (10, 14, 22)
PANEL = (20, 28, 41)
GREEN = (94, 226, 158)
WHITE = (244, 247, 251)
MUTED = (158, 172, 192)
RED = (255, 105, 117)


def main():
    pygame.init()
    pygame.display.set_caption("AIM Trainer — offline")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    title_font = pygame.font.SysFont("segoeui", 34, bold=True)
    font = pygame.font.SysFont("segoeui", 21)
    small_font = pygame.font.SysFont("segoeui", 16)

    score = shots = hits = 0
    started_at = None
    finished = False
    radius = 27
    target = (WIDTH // 2, HEIGHT // 2 + 25)
    last_feedback = "Kliknij START, aby rozpocząć trening"
    feedback_until = 0
    running = True

    def new_target():
        return (random.randint(55, WIDTH - 55), random.randint(135, HEIGHT - 55))

    def draw_button(rect, label, active=True):
        color = GREEN if active else (58, 75, 88)
        pygame.draw.rect(screen, color, rect, border_radius=12)
        text = font.render(label, True, (8, 17, 15) if active else MUTED)
        screen.blit(text, text.get_rect(center=rect.center))

    while running:
        now = pygame.time.get_ticks()
        remaining = 30 if started_at is None else max(0, (DURATION_MS - (now - started_at) + 999) // 1000)
        if started_at is not None and now - started_at >= DURATION_MS:
            finished = True

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                start_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 45, 200, 54)
                again_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 85, 200, 54)
                if started_at is None or finished:
                    if (started_at is None and start_rect.collidepoint(pos)) or (finished and again_rect.collidepoint(pos)):
                        score = shots = hits = 0
                        started_at = now
                        finished = False
                        target = new_target()
                        last_feedback = "Powodzenia!"
                        feedback_until = now + 900
                elif not finished:
                    shots += 1
                    dx, dy = pos[0] - target[0], pos[1] - target[1]
                    if dx * dx + dy * dy <= radius * radius:
                        hits += 1
                        score += 1
                        radius = max(17, 27 - score // 8)
                        target = new_target()
                        last_feedback = "Trafienie!"
                        feedback_until = now + 450
                    else:
                        last_feedback = "Pudło"
                        feedback_until = now + 450

        screen.fill(BG)
        pygame.draw.rect(screen, PANEL, (18, 18, WIDTH - 36, 76), border_radius=18)
        screen.blit(title_font.render("AIM TRAINER", True, WHITE), (38, 35))
        accuracy = round(hits / shots * 100) if shots else 0
        stats = f"Wynik  {score}       Celność  {accuracy}%       Czas  {remaining}s"
        stats_surface = font.render(stats, True, WHITE)
        screen.blit(stats_surface, (WIDTH - stats_surface.get_width() - 40, 45))

        if started_at is not None and not finished:
            pygame.draw.circle(screen, (23, 55, 49), target, radius + 8)
            pygame.draw.circle(screen, GREEN, target, radius)
            pygame.draw.circle(screen, WHITE, target, max(4, radius // 4))
            if now < feedback_until:
                message = small_font.render(last_feedback, True, GREEN if last_feedback == "Trafienie!" else MUTED)
                screen.blit(message, message.get_rect(center=(WIDTH // 2, 119)))
        elif finished:
            headline = title_font.render("Koniec rundy!", True, WHITE)
            screen.blit(headline, headline.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 65)))
            summary = font.render(f"Wynik: {score}  •  Celność: {accuracy}%  •  Strzały: {shots}", True, MUTED)
            screen.blit(summary, summary.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 15)))
            draw_button(pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 35, 200, 54), "Zagraj ponownie")
        else:
            headline = title_font.render("Trenuj refleks i celność", True, WHITE)
            screen.blit(headline, headline.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 75)))
            subtitle = font.render("Klikaj pojawiające się cele. Runda trwa 30 sekund.", True, MUTED)
            screen.blit(subtitle, subtitle.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
            draw_button(pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 15, 200, 54), "START")
        footer = small_font.render("Działa offline • ESC zamyka • Niezależny trening, nie modyfikuje innych gier", True, MUTED)
        screen.blit(footer, footer.get_rect(center=(WIDTH // 2, HEIGHT - 22)))
        pygame.display.flip()
        clock.tick(120)

    pygame.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
