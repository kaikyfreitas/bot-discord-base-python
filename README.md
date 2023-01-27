# Bot Discord Base (Python)



Uma estrutura base robusta e escalável para a criação de bots para Discord, utilizando Python e a biblioteca `discord.py`. O projeto é modularizado com o uso de **Cogs**, permitindo uma organização limpa e de fácil manutenção.

## ✨ Features

-   **Estrutura baseada em Cogs:** Comandos e eventos são organizados em módulos (arquivos) separados, facilitando a expansão.
-   **Carregamento Dinâmico:** O bot carrega automaticamente todos os cogs encontrados na pasta `src/cogs`.
-   **Gerenciamento de Credenciais:** Utiliza um arquivo `.env` para manter o token do bot e outras informações sensíveis seguras.
-   **Ambiente Virtual:** Instruções para uso com `venv`, garantindo que as dependências do projeto fiquem isoladas.

## 🚀 Tecnologias Utilizadas

-   [Python 3.9+](https://www.python.org/)
-   [discord.py](https://discordpy.readthedocs.io/)
-   [python-dotenv](https://github.com/theskumar/python-dotenv)

## 📦 Instalação e Configuração

Siga os passos abaixo para executar o bot localmente.

1.  **Clone o repositório:**
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd bot-discord-base-python
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    # Criar o ambiente
    python -m venv venv

    # Ativar (Windows)
    .\venv\Scripts\Activate

    # Ativar (Linux/macOS)
    # source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure suas credenciais:**
    -   Renomeie ou crie um arquivo `.env` na raiz do projeto.
    -   Adicione as seguintes linhas, substituindo pelos seus valores:
    ```
    DISCORD_TOKEN=SEU_TOKEN_DO_DISCORD_AQUI
    DISCORD_PREFIX=!
    ```

## ▶️ Como Executar

Com o ambiente virtual ativo e o arquivo `.env` configurado, inicie o bot com o seguinte comando:

```bash
python main.py