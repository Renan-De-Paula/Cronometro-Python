# ⏱️ Cronômetro em Python

Um projeto modular de cronômetro desenvolvido em Python, concebido para evoluir de uma ferramenta prática de linha de comando (CLI) até uma aplicação completa com interface gráfica (Front-end), registro de voltas (*laps*) e histórico de sessões.

---

## 📌 Funcionalidades Atuais

- ⏳ **Contagem precisa:** Medição em horas, minutos, segundos e centésimos de segundo.
- 🔄 **Atualização em tempo real:** Atualização dinâmica no terminal sem poluir a tela.
- 🛑 **Parada segura:** Interrupção via `Ctrl + C` com resumo do tempo total final.

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.8 ou superior instalado.

### Passo a passo
1. Clone este repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/cronometro.git
   cd cronometro
   ```

2. Execute o script principal:
   ```bash
   python cronometro.py
   ```

3. Controles:
   - **Enter:** Inicia a contagem do tempo.
   - **Ctrl + C:** Pausa e encerra o cronômetro exibindo o resultado final.

---

## 🗺️ Roadmap de Evolução

- [x] Versão inicial via Terminal (CLI)
- [ ] Interface Gráfica (Front-end Desktop / Web)
- [ ] Sistema de registro de voltas (*Laps / Parciais*)
- [ ] Modo Pomodoro / Temporizador regressivo
- [ ] Histórico e persistência de sessões de tempo
- [ ] Exportação de relatórios (CSV / JSON)

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** [Python](https://www.python.org/)
- **Módulos Nativos:** `time`, `sys`
- **Controle de Versão:** [Git](https://git-scm.com/) e [GitHub](https://github.com/)

---

## 📄 Licença

Este projeto está sob a licença MIT. Consulte o arquivo de licença para mais detalhes.
