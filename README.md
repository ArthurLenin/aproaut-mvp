# APROAUT — MVP de Gestão da Fila de Espera

Protótipo de aplicação web responsiva para apoiar a **APROAUT (Associação de Proteção aos Autistas de Ponta Grossa)** na gestão da fila de espera por atendimento especializado a pessoas com Transtorno do Espectro Autista (TEA).

Projeto desenvolvido na disciplina **Projeto de Software — Experiência Prática 1**, do curso de **Ciência da Computação (EAD)**.

---

## 📌 Problema

A APROAUT atende entre 200 e 250 famílias por mês, mas a demanda é muito maior que a capacidade. A lista de espera para atendimento psiquiátrico **ultrapassa 500 pessoas**, com relatos de espera de até **3 anos** por uma vaga.

Hoje, a gestão da fila é **manual**, o que gera:

- desorganização e perda de informações de cadastro;
- comunicação lenta e ineficiente com as famílias;
- dificuldade de priorizar casos de forma justa (idade, gravidade, tempo de espera);
- sobrecarga da equipe administrativa e assistencial.

---

## 🎯 Proposta do MVP

Uma **aplicação web responsiva** que informatiza o fluxo da fila, com foco em:

- cadastro digital de famílias e pessoas com TEA;
- motor de triagem por critérios objetivos (idade, gravidade e tempo de espera);
- painel visual da fila por especialidade;
- notificação de mudança de status às famílias.

O MVP **não** inclui prontuário eletrônico completo, aplicativo nativo nem integração com sistemas governamentais (SUS/e-SUS).

---

## 👥 Público-alvo

**Usuários diretos:** funcionários administrativos, assistentes sociais e coordenadores clínicos da APROAUT.

**Beneficiados indiretos:** famílias e pessoas com TEA atendidas e, principalmente, as que aguardam na fila de espera.

---

## 🌱 ODS relacionado

**ODS 3 — Saúde e Bem-Estar** (Meta 3.8 — cobertura universal de saúde).

O MVP contribui para tornar o acesso à fila mais **justo, transparente e informado**, sem resolver sozinho a ampliação da capacidade de atendimento, que depende de custeio e políticas públicas.

---

## 🖥️ Telas do protótipo

| Tela | Arquivo | Finalidade |
|---|---|---|
| Entrada principal / Login | `login.html` | Autenticação de usuários e acesso ao painel |
| Painel da fila / Cadastro | `painel.html` | Cadastro de família/pessoa e visualização da fila ordenada |
| Notificações | `notificacoes.html` | Acompanhamento e reenvio de avisos às famílias |

---

## 🧱 Arquitetura e tecnologias previstas

**Arquitetura:** monolito em camadas com MVC (Model-View-Controller).

- **Frontend do protótipo:** HTML5, CSS3, JavaScript (sem frameworks pesados).
- **Backend previsto:** Python 3.12 + FastAPI.
- **Persistência prevista:** PostgreSQL (via Supabase Free Tier) + SQLAlchemy + Alembic.
- **Autenticação prevista:** JWT com PyJWT e hash Argon2 via pwdlib.
- **Testes previstos:** pytest.

> O protótipo atual é **estático**, apenas para validação de interface e fluxo com a representante da APROAUT. A implementação do backend ocorrerá na próxima etapa.

---

## ♿ Acessibilidade

As telas foram construídas com foco em acessibilidade para uma equipe com letramento digital básico a intermediário:

- rótulos `<label for>` associados aos campos;
- área de toque mínima de 44×44 px nos botões;
- foco visível ao navegar por teclado;
- status com **texto + símbolo + cor** (não apenas cor);
- mensagens de erro com ícone e texto explicando o problema;
- layout responsivo para desktop e celular.

---

## 🔒 Segurança (prevista)

- Senhas **nunca** armazenadas em texto limpo, MD5 ou SHA-1; uso de **Argon2**.
- Validação de dados no cliente e **obrigatoriamente no servidor** (Pydantic).
- Consultas parametrizadas via ORM (SQLAlchemy), sem concatenação de entrada.
- Controle de autorização por perfil (admin, coordenador, assistente).
- Mensagens de erro genéricas em produção, sem expor dados internos.

---

<!-- Revisão técnica -->

## ▶️ Como executar localmente

### Opção 1 — XAMPP

1. Copie os arquivos `login.html`, `painel.html` e `notificacoes.html` para:
