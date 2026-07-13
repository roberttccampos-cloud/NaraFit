# 🏋️ Nara Fit - Sistema de Cadastro de Alunos

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter Notebook](https://img.shields.io/badge/Jupyter_Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)

</p>

## 📖 Sobre o Projeto

Este projeto foi desenvolvido como atividade integradora da **UC1 - Big Data Science** do **SENAC RJ**.

O objetivo é criar um sistema de cadastro de alunos para a academia **Nara Fit**, aplicando os principais conceitos da linguagem Python estudados durante a unidade, incluindo:

- Variáveis
- Estruturas de decisão
- Estruturas de repetição
- Listas
- Dicionários
- Funções
- Tratamento de exceções

---

## 🚀 Funcionalidades

O sistema executa via terminal e possui um menu interativo com as seguintes opções:

- ✅ Cadastrar novo aluno
- 📋 Listar todos os alunos cadastrados
- 📊 Exibir estatísticas da academia
- 🚪 Encerrar o sistema

---

## 📌 Cadastro de Alunos

Para cada aluno são informados:

- Nome
- Idade
- Peso (kg)
- Altura (m)

O sistema calcula automaticamente:

- IMC
- Classificação do IMC

### Classificação do IMC

| IMC | Classificação |
|------|---------------|
| Abaixo de 18.5 | Abaixo do peso |
| 18.5 até 24.9 | Peso normal |
| 25.0 até 29.9 | Sobrepeso |
| 30.0 ou mais | Obesidade |

---

## 📊 Estatísticas

O sistema apresenta automaticamente:

- Média de idade dos alunos
- Aluno mais novo
- Aluno mais velho
- Quantidade de alunos em cada faixa de IMC

---

## 🛡️ Validações

O projeto possui tratamento de exceções para impedir:

- Valores negativos
- Campos inválidos
- Erros de conversão de dados
- Interrupção inesperada da aplicação

---

## 🧠 Conceitos Aplicados

- `while`
- `if / elif / else`
- `try / except`
- Funções
- Listas
- Dicionários
- Laços `for`
- Cálculo do IMC
- Estatísticas utilizando estruturas de dados

---

## 📂 Estrutura do Projeto

```text
Nara-Fit/
│
├── main.py
├── README.md
└── assets/
```

---

## ▶️ Como executar

1. Clone o repositório

```bash
git clone https://github.com/seuusuario/nara-fit.git
```

2. Acesse a pasta

```bash
cd nara-fit
```

3. Execute o programa

```bash
python main.py
```

---

## 🎯 Objetivo Acadêmico

Este projeto foi desenvolvido como atividade prática para consolidar os conhecimentos iniciais de programação em Python, utilizando um cenário real de cadastro e gerenciamento de alunos de academia.

---

## 👨‍💻 Autor

**Robert Torres**

Projeto desenvolvido para fins acadêmicos no **SENAC RJ**.
