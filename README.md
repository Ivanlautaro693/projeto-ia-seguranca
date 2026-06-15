# Projeto IA Segurança - Detecção de Anomalias em APIs

## 📌 Descrição
Este projeto simula um sistema de cibersegurança para ambiente financeiro em nuvem, utilizando Inteligência Artificial e técnicas de detecção de anomalias para identificar possíveis ataques em APIs.

## 🧠 Tecnologias Utilizadas
- Python
- Pandas
- NumPy
- Scikit-learn (Isolation Forest)

## ⚙️ Funcionamento
O sistema gera logs simulados de requisições em APIs e aplica um modelo de Machine Learning (Isolation Forest) para identificar comportamentos anômalos que podem indicar ataques cibernéticos.

## 🚨 Resultado
O modelo identifica requisições suspeitas e gera um relatório classificando eventos como:
- NORMAL
- ANOMALIA (ATAQUE)

Além disso, exporta os dados processados para análise posterior.

## 📁 Arquivos
- anomaly_detector.py → código principal
- logs_classificados.csv → resultado da análise

## 📊 Objetivo
Demonstrar aplicação de IA e Big Data na detecção automatizada de ameaças cibernéticas em ambientes digitais modernos.

## 👨‍💻 Autor
Ivan Lautaro Fleitas Negreira
