# 🏆 wsBackend-Fabrica26.1

Aplicação web desenvolvida com **Django** para gerenciamento de ligas e times de futebol, com integração à API externa [TheSportsDB](https://www.thesportsdb.com/).

---

## 📸 Demonstração

<div style="display: flex; gap: 10px;">
    <img src="docs/images/ligas_list.png" alt="Lista de Ligas" width="48%">
    <img src="docs/images/time_list.png" alt="Lista de Times" width="48%">
</div>

### Detalhe do Time (Integração com API Externa)

<img src="docs/images/time_detail.png" alt="Detalhe do Time com Dados da API" width="100%">

### Painel Administrativo do Django

<img src="docs/images/admin_painel.png" alt="Painel Administrativo" width="100%">

---

## ✅ Funcionalidades

- Cadastro, listagem e exclusão de Ligas
- Cadastro, listagem, edição e exclusão de Times
- Relacionamento entre Time e Liga
- Integração com a API externa TheSportsDB
- Exibição de escudo, estádio, capacidade, uniforme e Instagram via API
- Interface com Django Templates + CSS customizado
- Fixture com dados iniciais (Brasileirão e Premier League)

---

## 🔌 API Externa

A aplicação consome a [TheSportsDB](https://www.thesportsdb.com/) para buscar dados dos times pelo nome:
```
GET https://www.thesportsdb.com/api/v1/json/3/searchteams.php?t={nome_do_time}
```

Dados exibidos: escudo, estádio, capacidade, uniforme, ano de fundação e Instagram.

---

## 🗃️ Modelos

**Liga** (Nome, País) e **Time** (Nome, Cidade, Liga)

---

## 🐳 Como Rodar

**Pré-requisito:** ter o [Docker](https://www.docker.com/) instalado.
```bash
git clone https://github.com/henriquematheussilva21-coder/wsBackend-Fabrica26.1.git
cd wsBackend-Fabrica26.1
docker-compose up --build
```

Acesse: [http://localhost:8000/ligas/](http://localhost:8000/ligas/)

---

## 📌 Rotas

| Rota | Descrição |
|------|-----------|
| `/ligas/` | Listagem e cadastro de ligas |
| `/times/` | Listagem de times |
| `/times/novo/` | Cadastro de novo time |
| `/times/<pk>/` | Detalhe do time + dados da API |
| `/times/<pk>/editar/` | Edição de time |
| `/times/<pk>/deletar/` | Exclusão de time |
| `/admin/` | Painel administrativo |

---

## 👤 Autor

**Matheus Henrique** — Fábrica de Software 26.1
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/matheus-henrique-7062b5360/)

---

## 🛠️ Processo de Desenvolvimento

A arquitetura e a documentação deste projeto foram otimizadas com auxílio de ferramentas de **Inteligência Artificial**, visando a implementação de boas práticas de **Containerização (Docker)** e a garantia de integridade dos dados iniciais (Fixtures).