# Baza danych i mini-API dostępności defibrylatorów AED we Wrocławiu

## Cel projektu i problem badawczy
Celem projektu jest stworzenie bazy danych lokalizacji defibrylatorów AED we Wrocławiu, analiza ich rozmieszczenia w podziale na dzielnice (w tym dostępności całodobowej 24/7) oraz udostępnienie danych poprzez REST API pozwalające szybko odnaleźć najbliższe urządzenie.

## Wymagania uruchomieniowe
- Docker oraz Docker Compose (zalecane)
- Alternatywnie: Python 3.11+

## Uruchomienie aplikacji (Docker)
1. Sklonuj repozytorium i przejdź do katalogu projektu.
2. Uruchom kontener poleceniem:
   ```bash
   docker-compose up --build

