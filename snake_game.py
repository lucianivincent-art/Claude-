import pygame
import random
import sys

# Initialisation de pygame
pygame.init()

# Constantes
LARGEUR = 600
HAUTEUR = 400
TAILLE_CASE = 20
FPS_MIN = 5
FPS_MAX = 25
FPS_DEFAULT = 10

# Couleurs
NOIR = (0, 0, 0)
VERT = (0, 200, 0)
VERT_CLAIR = (100, 220, 100)
VERT_FONCE = (0, 150, 0)
VERT_TRES_FONCE = (0, 100, 0)
ROUGE = (200, 50, 50)
ROUGE_FONCE = (150, 30, 30)
BLANC = (255, 255, 255)
GRIS = (40, 40, 40)
JAUNE = (255, 220, 0)
ORANGE = (255, 150, 0)

# Directions
HAUT = (0, -1)
BAS = (0, 1)
GAUCHE = (-1, 0)
DROITE = (1, 0)


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        x = LARGEUR // 2
        y = HAUTEUR // 2
        self.corps = [(x, y), (x - TAILLE_CASE, y), (x - 2 * TAILLE_CASE, y)]
        self.direction = DROITE

    def deplacer(self):
        tete_x, tete_y = self.corps[0]
        dx, dy = self.direction
        nouvelle_tete = (tete_x + dx * TAILLE_CASE, tete_y + dy * TAILLE_CASE)
        self.corps.insert(0, nouvelle_tete)
        self.corps.pop()

    def grandir(self):
        self.corps.append(self.corps[-1])

    def changer_direction(self, nouvelle_direction):
        # Empêcher le demi-tour
        if (nouvelle_direction[0] * -1, nouvelle_direction[1] * -1) != self.direction:
            self.direction = nouvelle_direction

    def collision_mur(self):
        tete_x, tete_y = self.corps[0]
        return tete_x < 0 or tete_x >= LARGEUR or tete_y < 0 or tete_y >= HAUTEUR

    def collision_soi(self):
        return self.corps[0] in self.corps[1:]

    def dessiner(self, ecran):
        nb_segments = len(self.corps)

        # Dessiner le corps (du dernier au premier pour que la tête soit au-dessus)
        for i in range(nb_segments - 1, -1, -1):
            segment = self.corps[i]
            centre_x = segment[0] + TAILLE_CASE // 2
            centre_y = segment[1] + TAILLE_CASE // 2

            if i == 0:
                # === TÊTE ===
                rayon_tete = TAILLE_CASE // 2 + 2

                # Forme de la tête (ovale allongé dans la direction)
                if self.direction in [GAUCHE, DROITE]:
                    pygame.draw.ellipse(ecran, VERT,
                        (centre_x - rayon_tete - 3, centre_y - rayon_tete + 2,
                         rayon_tete * 2 + 6, rayon_tete * 2 - 4))
                    pygame.draw.ellipse(ecran, VERT_CLAIR,
                        (centre_x - rayon_tete - 1, centre_y - rayon_tete + 4,
                         rayon_tete * 2 + 2, rayon_tete - 2))
                else:
                    pygame.draw.ellipse(ecran, VERT,
                        (centre_x - rayon_tete + 2, centre_y - rayon_tete - 3,
                         rayon_tete * 2 - 4, rayon_tete * 2 + 6))
                    pygame.draw.ellipse(ecran, VERT_CLAIR,
                        (centre_x - rayon_tete + 4, centre_y - rayon_tete - 1,
                         rayon_tete - 2, rayon_tete * 2 + 2))

                # Yeux
                oeil_rayon = 4
                pupille_rayon = 2

                if self.direction == DROITE:
                    oeil1 = (centre_x + 4, centre_y - 5)
                    oeil2 = (centre_x + 4, centre_y + 5)
                    langue_start = (centre_x + rayon_tete + 2, centre_y)
                    langue_end = (centre_x + rayon_tete + 10, centre_y)
                    langue_fork1 = (centre_x + rayon_tete + 14, centre_y - 4)
                    langue_fork2 = (centre_x + rayon_tete + 14, centre_y + 4)
                elif self.direction == GAUCHE:
                    oeil1 = (centre_x - 4, centre_y - 5)
                    oeil2 = (centre_x - 4, centre_y + 5)
                    langue_start = (centre_x - rayon_tete - 2, centre_y)
                    langue_end = (centre_x - rayon_tete - 10, centre_y)
                    langue_fork1 = (centre_x - rayon_tete - 14, centre_y - 4)
                    langue_fork2 = (centre_x - rayon_tete - 14, centre_y + 4)
                elif self.direction == HAUT:
                    oeil1 = (centre_x - 5, centre_y - 4)
                    oeil2 = (centre_x + 5, centre_y - 4)
                    langue_start = (centre_x, centre_y - rayon_tete - 2)
                    langue_end = (centre_x, centre_y - rayon_tete - 10)
                    langue_fork1 = (centre_x - 4, centre_y - rayon_tete - 14)
                    langue_fork2 = (centre_x + 4, centre_y - rayon_tete - 14)
                else:  # BAS
                    oeil1 = (centre_x - 5, centre_y + 4)
                    oeil2 = (centre_x + 5, centre_y + 4)
                    langue_start = (centre_x, centre_y + rayon_tete + 2)
                    langue_end = (centre_x, centre_y + rayon_tete + 10)
                    langue_fork1 = (centre_x - 4, centre_y + rayon_tete + 14)
                    langue_fork2 = (centre_x + 4, centre_y + rayon_tete + 14)

                # Dessiner les yeux
                pygame.draw.circle(ecran, JAUNE, oeil1, oeil_rayon)
                pygame.draw.circle(ecran, JAUNE, oeil2, oeil_rayon)
                pygame.draw.circle(ecran, NOIR, oeil1, pupille_rayon)
                pygame.draw.circle(ecran, NOIR, oeil2, pupille_rayon)

                # Dessiner la langue fourchue
                pygame.draw.line(ecran, ROUGE, langue_start, langue_end, 2)
                pygame.draw.line(ecran, ROUGE, langue_end, langue_fork1, 2)
                pygame.draw.line(ecran, ROUGE, langue_end, langue_fork2, 2)

            elif i == nb_segments - 1:
                # === QUEUE (effilée) ===
                rayon = TAILLE_CASE // 4
                pygame.draw.circle(ecran, VERT_FONCE, (centre_x, centre_y), rayon)

                # Pointe de la queue
                if i > 0:
                    prev = self.corps[i - 1]
                    dx = segment[0] - prev[0]
                    dy = segment[1] - prev[1]
                    pointe_x = centre_x + dx // 2
                    pointe_y = centre_y + dy // 2
                    pygame.draw.circle(ecran, VERT_TRES_FONCE, (pointe_x, pointe_y), rayon // 2)
            else:
                # === CORPS ===
                # Dégradé de couleur selon la position
                ratio = i / nb_segments
                r = int(0 + ratio * 0)
                g = int(180 - ratio * 60)
                b = int(0 + ratio * 0)
                couleur_corps = (r, g, b)

                # Corps principal (cercle)
                rayon = TAILLE_CASE // 2 - 1
                pygame.draw.circle(ecran, couleur_corps, (centre_x, centre_y), rayon)

                # Motif écailles (petits cercles plus clairs)
                if i % 2 == 0:
                    pygame.draw.circle(ecran, VERT_CLAIR, (centre_x, centre_y), rayon // 2)


class Nourriture:
    def __init__(self):
        self.position = (0, 0)
        self.placer_aleatoire([])

    def placer_aleatoire(self, corps_snake):
        while True:
            x = random.randint(0, (LARGEUR - TAILLE_CASE) // TAILLE_CASE) * TAILLE_CASE
            y = random.randint(0, (HAUTEUR - TAILLE_CASE) // TAILLE_CASE) * TAILLE_CASE
            if (x, y) not in corps_snake:
                self.position = (x, y)
                break

    def dessiner(self, ecran):
        centre_x = self.position[0] + TAILLE_CASE // 2
        centre_y = self.position[1] + TAILLE_CASE // 2
        rayon = TAILLE_CASE // 2

        # Pomme (forme principale)
        pygame.draw.circle(ecran, ROUGE, (centre_x, centre_y), rayon)
        pygame.draw.circle(ecran, ROUGE_FONCE, (centre_x - 3, centre_y + 3), rayon - 3)

        # Reflet lumineux
        pygame.draw.circle(ecran, (255, 100, 100), (centre_x - 3, centre_y - 3), 3)

        # Tige
        pygame.draw.line(ecran, VERT_TRES_FONCE, (centre_x, centre_y - rayon),
                        (centre_x + 2, centre_y - rayon - 5), 2)

        # Petite feuille
        feuille = [(centre_x + 2, centre_y - rayon - 3),
                   (centre_x + 7, centre_y - rayon - 6),
                   (centre_x + 5, centre_y - rayon - 2)]
        pygame.draw.polygon(ecran, VERT, feuille)


class Jeu:
    def __init__(self):
        self.ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
        pygame.display.set_caption("Snake")
        self.horloge = pygame.time.Clock()
        self.police = pygame.font.Font(None, 36)
        self.reset()

    def reset(self):
        self.snake = Snake()
        self.nourriture = Nourriture()
        self.score = 0
        self.game_over = False
        self.vitesse = FPS_DEFAULT

    def gerer_evenements(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.reset()
                else:
                    if event.key == pygame.K_UP:
                        self.snake.changer_direction(HAUT)
                    elif event.key == pygame.K_DOWN:
                        self.snake.changer_direction(BAS)
                    elif event.key == pygame.K_LEFT:
                        self.snake.changer_direction(GAUCHE)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.changer_direction(DROITE)
                    elif event.key in [pygame.K_PLUS, pygame.K_KP_PLUS, pygame.K_EQUALS]:
                        self.vitesse = min(self.vitesse + 2, FPS_MAX)
                    elif event.key in [pygame.K_MINUS, pygame.K_KP_MINUS]:
                        self.vitesse = max(self.vitesse - 2, FPS_MIN)

    def mettre_a_jour(self):
        if self.game_over:
            return

        self.snake.deplacer()

        # Vérifier collision avec nourriture
        if self.snake.corps[0] == self.nourriture.position:
            self.snake.grandir()
            self.score += 10
            self.nourriture.placer_aleatoire(self.snake.corps)

        # Vérifier game over
        if self.snake.collision_mur() or self.snake.collision_soi():
            self.game_over = True

    def dessiner_grille(self):
        for x in range(0, LARGEUR, TAILLE_CASE):
            for y in range(0, HAUTEUR, TAILLE_CASE):
                rect = pygame.Rect(x, y, TAILLE_CASE, TAILLE_CASE)
                pygame.draw.rect(self.ecran, GRIS, rect, 1)

    def dessiner(self):
        self.ecran.fill(NOIR)
        self.dessiner_grille()
        self.snake.dessiner(self.ecran)
        self.nourriture.dessiner(self.ecran)

        # Afficher le score et la vitesse
        texte_score = self.police.render(f"Score: {self.score}", True, BLANC)
        self.ecran.blit(texte_score, (10, 10))

        texte_vitesse = self.police.render(f"Vitesse: {self.vitesse}  (+/-)", True, BLANC)
        self.ecran.blit(texte_vitesse, (LARGEUR - 220, 10))

        if self.game_over:
            texte_game_over = self.police.render("GAME OVER - Espace pour rejouer", True, BLANC)
            rect = texte_game_over.get_rect(center=(LARGEUR // 2, HAUTEUR // 2))
            self.ecran.blit(texte_game_over, rect)

        pygame.display.flip()

    def executer(self):
        while True:
            self.gerer_evenements()
            self.mettre_a_jour()
            self.dessiner()
            self.horloge.tick(self.vitesse)


if __name__ == "__main__":
    jeu = Jeu()
    jeu.executer()
