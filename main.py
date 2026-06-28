import pygame
import sys

pygame.init()
pygame.font.init()

LARGURA_TELA = 800
ALTURA_TELA = 600
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Demo: PacSquare - Nicolly Brasil")

relogio = pygame.time.Clock()
FPS = 60
fonte_grande = pygame.font.SysFont("Arial", 64, bold=True)
fonte_pequena = pygame.font.SysFont("Arial", 32)

# ==========================================
# CONFIGURAÇÃO DO JOGADOR
# ==========================================
tamanho_jogador = 30
jogador_rect = pygame.Rect(45, 45, tamanho_jogador, tamanho_jogador)
velocidade_jogador = 3

direcao_x = 0
direcao_y = 0
prox_dir_x = 0
prox_dir_y = 0

# ==========================================
# CONFIGURAÇÃO DO LABIRINTO
# ==========================================
TAMANHO_BLOCO = 40
mapa = [
    "WWWWWWWWWWWWWWWWWWWW",
    "W D      W       D W",
    "W WWWWWW W WWWWWWW W",
    "W W    D         W W",
    "W W WWWWWWWWWWWW W W",
    "W                  W",
    "W WWWW WWWWW WWWWW W",
    "W   D    W         W",
    "WWWWWW W W W WWWWWWW",
    "W        W       D W",
    "W WWWWWWWWWWWWWWWW W",
    "W                  W",
    "W WWWWWWWWWWWWWWWW W",
    "W       D          W",
    "WWWWWWWWWWWWWWWWWWWW"
]

paredes = []
for linha_idx, linha in enumerate(mapa):
    for col_idx, celula in enumerate(linha):
        if celula == "W":
            paredes.append(pygame.Rect(col_idx * TAMANHO_BLOCO, linha_idx * TAMANHO_BLOCO, TAMANHO_BLOCO, TAMANHO_BLOCO))

def criar_itens():
    lista_itens = []
    for l_idx, linha in enumerate(mapa):
        for c_idx, celula in enumerate(linha):
            if celula == "D":
                item_x = c_idx * TAMANHO_BLOCO + (TAMANHO_BLOCO - 20) // 2
                item_y = l_idx * TAMANHO_BLOCO + (TAMANHO_BLOCO - 20) // 2
                lista_itens.append(pygame.Rect(item_x, item_y, 20, 20))
    return lista_itens

itens = criar_itens()

# ==========================================
# CONFIGURAÇÃO DOS INIMIGOS
# ==========================================
tamanho_inimigo = 30
# Adicionado um "empurrão" inicial no dx para eles já começarem andando
inimigos = [
    {"rect": pygame.Rect(725, 525, tamanho_inimigo, tamanho_inimigo), "velocidade": 1, "dx": -1, "dy": 0},
    {"rect": pygame.Rect(45, 525, tamanho_inimigo, tamanho_inimigo), "velocidade": 2, "dx": 2, "dy": 0}
]

estado_jogo = "menu"

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
            
        if estado_jogo == "menu" and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN:
                estado_jogo = "jogando"
                
        elif estado_jogo == "jogando" and evento.type == pygame.KEYDOWN:
            if evento.key in [pygame.K_LEFT, pygame.K_a]:
                prox_dir_x = -velocidade_jogador
                prox_dir_y = 0
            elif evento.key in [pygame.K_RIGHT, pygame.K_d]:
                prox_dir_x = velocidade_jogador
                prox_dir_y = 0
            elif evento.key in [pygame.K_UP, pygame.K_w]:
                prox_dir_x = 0
                prox_dir_y = -velocidade_jogador
            elif evento.key in [pygame.K_DOWN, pygame.K_s]:
                prox_dir_x = 0
                prox_dir_y = velocidade_jogador

        elif estado_jogo in ["vitoria", "derrota"] and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r:  
                jogador_rect.x, jogador_rect.y = 45, 45
                direcao_x, direcao_y = 0, 0
                prox_dir_x, prox_dir_y = 0, 0
                
                itens = criar_itens()
                
                inimigos[0]["rect"].x, inimigos[0]["rect"].y = 725, 525
                inimigos[0]["dx"], inimigos[0]["dy"] = -inimigos[0]["velocidade"], 0
                
                inimigos[1]["rect"].x, inimigos[1]["rect"].y = 45, 525
                inimigos[1]["dx"], inimigos[1]["dy"] = inimigos[1]["velocidade"], 0
                
                estado_jogo = "jogando"
                
            elif evento.key == pygame.K_ESCAPE:  
                rodando = False

    if estado_jogo == "jogando":
        # ==========================================
        # MOVIMENTAÇÃO DO JOGADOR
        # ==========================================
        if prox_dir_x != 0 or prox_dir_y != 0:
            rect_ideal = jogador_rect.copy()
            virou = False
            
            if prox_dir_x != 0:
                centro_y_ideal = (jogador_rect.centery // TAMANHO_BLOCO) * TAMANHO_BLOCO + (TAMANHO_BLOCO // 2)
                rect_ideal.centery = centro_y_ideal
                rect_ideal.x += prox_dir_x
                if not any(rect_ideal.colliderect(p) for p in paredes):
                    jogador_rect.centery = centro_y_ideal  
                    direcao_x = prox_dir_x
                    direcao_y = 0
                    virou = True
                    
            elif prox_dir_y != 0:
                centro_x_ideal = (jogador_rect.centerx // TAMANHO_BLOCO) * TAMANHO_BLOCO + (TAMANHO_BLOCO // 2)
                rect_ideal.centerx = centro_x_ideal
                rect_ideal.y += prox_dir_y
                if not any(rect_ideal.colliderect(p) for p in paredes):
                    jogador_rect.centerx = centro_x_ideal  
                    direcao_x = 0
                    direcao_y = prox_dir_y
                    virou = True
            
            if virou:
                prox_dir_x = 0
                prox_dir_y = 0

        jogador_rect.x += direcao_x
        for parede in paredes:
            if jogador_rect.colliderect(parede):
                if direcao_x > 0: jogador_rect.right = parede.left
                if direcao_x < 0: jogador_rect.left = parede.right
                direcao_x = 0

        jogador_rect.y += direcao_y
        for parede in paredes:
            if jogador_rect.colliderect(parede):
                if direcao_y > 0: jogador_rect.bottom = parede.top
                if direcao_y < 0: jogador_rect.top = parede.bottom
                direcao_y = 0

        # ==========================================
        # INTELIGÊNCIA ARTIFICIAL: NAVEGAÇÃO POR NÓS (GRID)
        # ==========================================
        for inimigo in inimigos:
            i_rect = inimigo["rect"]
            vel = inimigo["velocidade"]
            
            # Só toma decisão se estiver exatamente alinhado no centro do bloco
            if i_rect.centerx % TAMANHO_BLOCO == 20 and i_rect.centery % TAMANHO_BLOCO == 20:
                # Descobre em qual bloco da matriz o inimigo está
                coluna = i_rect.centerx // TAMANHO_BLOCO
                linha = i_rect.centery // TAMANHO_BLOCO
                
                direcoes_validas = []
                
                # Lê a matriz diretamente para saber se tem parede nos vizinhos
                if mapa[linha - 1][coluna] != "W": direcoes_validas.append((0, -vel))  # Cima
                if mapa[linha + 1][coluna] != "W": direcoes_validas.append((0, vel))   # Baixo
                if mapa[linha][coluna - 1] != "W": direcoes_validas.append((-vel, 0))  # Esquerda
                if mapa[linha][coluna + 1] != "W": direcoes_validas.append((vel, 0))   # Direita
                
                # Proíbe dar meia-volta se houver outras opções
                if len(direcoes_validas) > 1:
                    reverso = (-inimigo["dx"], -inimigo["dy"])
                    if reverso in direcoes_validas:
                        direcoes_validas.remove(reverso)
                
                # Escolhe a direção que mais aproxima do jogador
                if direcoes_validas:
                    melhor_dx, melhor_dy = direcoes_validas[0]
                    menor_distancia = float('inf')
                    
                    for dx, dy in direcoes_validas:
                        # Calcula a distância baseada na PRÓXIMA encruzilhada, e não um pixel à frente
                        futuro_x = i_rect.centerx + (dx/vel) * TAMANHO_BLOCO
                        futuro_y = i_rect.centery + (dy/vel) * TAMANHO_BLOCO
                        dist = (futuro_x - jogador_rect.centerx)**2 + (futuro_y - jogador_rect.centery)**2
                        
                        if dist < menor_distancia:
                            menor_distancia = dist
                            melhor_dx, melhor_dy = dx, dy
                    
                    inimigo["dx"] = melhor_dx
                    inimigo["dy"] = melhor_dy

            # Aplica o movimento escolhido livremente
            i_rect.x += inimigo["dx"]
            i_rect.y += inimigo["dy"]
            
            # Verifica colisão com o jogador
            if jogador_rect.colliderect(i_rect):
                estado_jogo = "derrota"

        # ==========================================
        # COLETA DE ITENS
        # ==========================================
        for item in itens[:]:
            if jogador_rect.colliderect(item): 
                itens.remove(item)
        if not itens: 
            estado_jogo = "vitoria"

    # ==========================================
    # RENDERIZAÇÃO
    # ==========================================
    tela.fill((30, 30, 30))
    
    if estado_jogo == "menu":
        tela.blit(fonte_grande.render("PacSquare - Nicolly Brasil", True, (255, 255, 255)), (120, 150))
        tela.blit(fonte_pequena.render("Controles: WASD/Setas (Toque para mover)", True, (200, 200, 200)), (140, 250))
        tela.blit(fonte_pequena.render("Colete todos os dados sem ser pego para vencer!", True, (255, 255, 0)), (200, 300))
        tela.blit(fonte_pequena.render("Pressione ENTER para começar", True, (0, 255, 100)), (220, 400))
        
    elif estado_jogo == "jogando":
        for parede in paredes:
            pygame.draw.rect(tela, (20, 20, 150), parede)

        for item in itens: 
            pygame.draw.rect(tela, (50, 150, 255), item)
            
        pygame.draw.rect(tela, (0, 255, 100), jogador_rect)
            
        for i in inimigos: 
            pygame.draw.rect(tela, (255, 50, 50), i["rect"])
    
    elif estado_jogo in ["vitoria", "derrota"]:
        mensagem = "VITÓRIA!" if estado_jogo == "vitoria" else "DERROTA!"
        cor = (0, 255, 0) if estado_jogo == "vitoria" else (255, 0, 0)
        
        tela.blit(fonte_grande.render(mensagem, True, cor), (260, 180))
        tela.blit(fonte_pequena.render("Pressione R para Jogar Novamente", True, (255, 255, 255)), (190, 300))
        tela.blit(fonte_pequena.render("Pressione ESC para Sair", True, (160, 160, 160)), (260, 360))

    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
sys.exit()