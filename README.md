# Baza danych i mini-API dostępności defibrylatorów AED we Wrocławiu

## Cel projektu i problem badawczy
Celem projektu jest stworzenie bazy danych lokalizacji defibrylatorów AED we Wrocławiu, analiza ich rozmieszczenia w podziale na dzielnice (w tym dostępności całodobowej 24/7) oraz udostępnienie danych poprzez REST API pozwalające szybko odnaleźć najbliższe urządzenie.

## Wymagania uruchomieniowe
- Docker oraz Docker Compose (zalecane)
- Alternatywnie: Python 3.11+

## Uruchomienie aplikacji (Docker)
1. Sklonuj repozytorium i przejdź do katalogu projektu.
2. Uruchom kontener poleceniem:
   `docker-compose up --build`
3. Dokumentacja interaktywna API (Swagger UI) dostępna jest pod adresem: `http://127.0.0.1:8000/docs`

## Główne funkcjonalności API
- `GET /aed` – pobranie listy wszystkich stacji (obsługa formatów JSON oraz GeoJSON)
- `GET /aed/nearest` – wyszukanie najbliższego defibrylatora na podstawie współrzędnych geograficznych
- `GET /aed/stats` – statystyki rozmieszczenia punktów w dzielnicach Wrocławia oraz dostępności 24/7

## Dokumentacja i wizualizacja danych
W folderze `docs/` znajdują się dodatkowe materiały projektowe:
- `mapa_aed_wroclaw.png` – analiza przestrzenna rozmieszczenia punktów AED wraz ze strefami zasięgu (300 m) wykonana w QGIS
- `harmonogram_gantt.xlsx` – harmonogram realizacji projektu oraz wykres i statystyki podziału stacji na dzielnice

## Skład zespołu
- Natalia Szydłoś
- Karolina Sipowicz
- Natalia Smolara
