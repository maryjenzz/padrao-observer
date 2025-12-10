RELATÓRIO DE APLICAÇÃO DO PADRÃO OBSERVER (SIMULAÇÃO DE PODCAST)
------------------------------------------------------------------

**1. OBJETIVO**

O projeto teve como objetivo implementar a simulação de um sistema de distribuição de podcasts utilizando o padrão de projeto *Observer*. O cenário simula um servidor (Publisher) que disponibiliza novos episódios aleatoriamente, notificando o cliente (Subscriber/Agregador) passivamente sempre que um novo conteúdo surge, eliminando a necessidade de o cliente fazer verificações constantes (*polling*).

**2. APLICAÇÃO DO PADRÃO OBSERVER (PAPÉIS E CLASSES)**

O padrão Observer estabelece uma relação de dependência "um-para-muitos" entre a fonte de dados e seus consumidores.

* **Interfaces:** Foram definidas duas classes abstratas (interfaces):
    * `Subject`: Responsável por gerenciar a lista de inscritos (`_observers`), com os métodos `attach()` para inscrever e `notify()` para disparar a atualização.
    * `Observer`: Define o contrato de atualização, obrigando a implementação do método `update(episodio)`.

* **Publisher (O Sujeito Concreto):** A classe `PodcastPublisher` herda de `Subject`. Quando um novo episódio é simulado no método `iniciar_transmissao`, o `PodcastPublisher` invoca `self.notify(ep)`, passando o dado do episódio para todos os inscritos.

* **Subscriber (O Observador Concreto):** A classe `AgregadorPodcast` herda de `Observer`. Ela implementa o método `update()`, que é chamado externamente pelo Publisher. Ao ser acionado, o `AgregadorPodcast` recebe o `episodio` e o adiciona ao seu `catalogo_local`.

**3. FLUXO DE COMUNICAÇÃO (PUSH)**

O fluxo segue o modelo *Push Notification*:

1.  **Inscrição:** O objeto do cliente (`meu_celular`) se inscreve no servidor (`jovem_nerd_rss`) usando o método `attach()`.
2.  **Transmissão:** O método `iniciar_transmissao` do Publisher é executado em uma *Thread* separada, simulando a chegada de episódios em segundo plano, a cada 5 a 10 segundos.
3.  **Notificação:** Ao simular um novo episódio, o Publisher usa `notify()`, que força a execução do método `update()` em cada objeto `AgregadorPodcast` inscrito.

O resultado é um sistema onde o consumidor (Agregador) não precisa saber *quando* o dado será criado, apenas reage à notificação, garantindo o desacoplamento entre as classes.
