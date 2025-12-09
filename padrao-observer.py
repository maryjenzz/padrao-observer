import time
import random
import threading
from abc import ABC, abstractmethod

# --- INTERFACES DO PADRÃO OBSERVER ---

class Observer(ABC):
    """Interface para o Subscriber (Ouvinte/Agregador)"""
    @abstractmethod
    def update(self, episodio):
        pass

class Subject(ABC):
    """Interface para o Publisher (Fonte dos dados)"""
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer):
        try:
            self._observers.remove(observer)
        except ValueError:
            pass

    def notify(self, episodio):
        for observer in self._observers:
            observer.update(episodio)

# --- IMPLEMENTAÇÃO CONCRETA ---

class PodcastPublisher(Subject):
    """
    O Publisher mantém os episódios e notifica os inscritos.
    Simula um servidor de RSS.
    """
    def __init__(self):
        super().__init__()
        self.episodios_disponiveis = [] # Histórico do servidor
        self.running = True # Controle da thread

    def iniciar_transmissao(self):
        """
        Simula a publicação de episódios em tempos aleatórios.
        Roda em uma thread separada para não bloquear o menu.
        """
        banco_de_episodios = [
            "Episódio 01: A História do Rádio",
            "Episódio 02: O Surgimento do RSS",
            "Episódio 03: Entrevista com Criadores",
            "Episódio 04: Crimes Reais e Investigação",
            "Episódio 05: O Futuro do Áudio"
        ]

        for ep in banco_de_episodios:
            if not self.running: break
            
            # Intervalo aleatório entre 5 e 10 segundos
            tempo_espera = random.randint(5, 10)
            time.sleep(tempo_espera)
            
            # Atualiza lista interna
            self.episodios_disponiveis.append(ep)
            
            # NOTIFICA os subscribers (Padrão Observer)
            self.notify(ep)
        
        # Fim da simulação
        self.notify("--- FIM DA TEMPORADA ---")

class AgregadorPodcast(Observer):
    """
    O Subscriber (Cliente) mantém apenas o que recebeu do Publisher.
    """
    def __init__(self, nome):
        self.nome = nome
        self.catalogo_local = []

    def update(self, episodio):
        """
        Método chamado automaticamente pelo Publisher quando há novidade.
        """
        self.catalogo_local.append(episodio)
        print(f"\n[NOTIFICAÇÃO PUSH] Novo conteúdo recebido: {episodio}")
        print("Pressione [ENTER] no menu para atualizar a visualização.\n>> ", end="")

    def listar_episodios(self):
        print(f"\n--- Catálogo Local de {self.nome} ---")
        if not self.catalogo_local:
            print("Nenhum episódio baixado ainda.")
        else:
            for item in self.catalogo_local:
                print(f"🎧 {item}")
        print("---------------------------------------")

# --- CLIENTE / MENU ---

def main():
    # 1. Instanciação
    jovem_nerd_rss = PodcastPublisher()
    meu_celular = AgregadorPodcast("Meu Agregador Mobile")

    # 2. Inscrição (O cliente se inscreve no publisher)
    jovem_nerd_rss.attach(meu_celular)

    # 3. Iniciar simulação do Publisher em background (Thread)
    # Isso permite que os episódios cheguem enquanto você usa o menu
    thread_publisher = threading.Thread(target=jovem_nerd_rss.iniciar_transmissao)
    thread_publisher.start()

    # 4. Loop Infinito do Menu
    print(">>> Sistema de Podcast Iniciado <<<")
    print("O Publisher está enviando episódios aleatoriamente em segundo plano...")
    
    while True:
        print("\n=== MENU DO USUÁRIO ===")
        print("1. Consultar Catálogo Local")
        print("2. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            meu_celular.listar_episodios()
        elif opcao == '2':
            print("Saindo do sistema...")
            jovem_nerd_rss.running = False # Para a thread
            break
        else:
            print("Opção inválida.")

    # Aguarda a thread encerrar se necessário (limpeza)
    if thread_publisher.is_alive():
        thread_publisher.join(timeout=1)

if __name__ == "__main__":
    main()