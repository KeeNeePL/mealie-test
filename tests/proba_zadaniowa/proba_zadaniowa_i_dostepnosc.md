# Zadanie 2. Próba zadaniowa i ocena dostępności

**Badane zadanie** (to samo co w Zadaniu 1): dodanie składników przepisu do listy zakupów.

---

## 1. Instrukcja próby zadaniowej

### Dla prowadzącego – przygotowanie

- Mealie uruchomione, uczestnik zalogowany, widoczna strona główna.
- W systemie istnieje przepis **Chocolate Crinkle Cookies** i co najmniej dwie listy zakupów.
- Lista zakupow jest pusta.
- Nie podpowiadaj ścieżki. Pomóż dopiero, gdy uczestnik o to poprosi albo utknie na ponad 60 s (zapisz to jako pomoc).

### Dla uczestnika – treść zadania

> Planujesz w weekend upiec ciasteczka *Chocolate Crinkle Cookies*. Czekoladę już masz w domu.
> Chcesz utworzyć listę zakupów z potrzebnymi pozostałymi składnikami.

### Karta obserwacji

| Pole | Wynik |
|---|---|
| Ukończenie | samodzielnie; z pomocą; brak ukończenia |
| Czas wykonania  | 5:35  |
| Błędne działania  | - Uczestnik nie wiedział, że istnieje możliwość automatycznego  utworzenia listy zakupów z przepisu i próbował dodać każdy składnik własnoręcznie, przeklikując z karty przepisu na kartę listy zakupów<br> - Uczestnik próbował szukać możliwości dodania składników do listy zakupów przy wypisanych składnikach  |
| Miejsca zawahania | - Uczestnik zawahał się czy powinien "krążyć" między kartami<br> - Uczestnik nie rozumiał gdzie ma utworzyć listę ze składników |
| Pomoc prowadzącego  | - Podpowiedź, że istnieje możliwość automatycznego utworzenia listy zakupów<br>- Podpowiedź gdzie znaleźć taką opcję  |

---

## 2. Pytania po wykonaniu zadania

1. Jak łatwe było wykonanie zadania w skali od 1 do 5? (1 – bardzo trudne, 5 – bardzo łatwe)
2
2. Co było najtrudniejsze albo najmniej zrozumiałe?
Znalezienie odpowiedniej opcji, brak informacji o jej istnieniu.
---

## 3. Porównianie wyników z wędrówką poznawczą i oceną heurystyczną

| Przewidywanie z Zadania 1 | Wynik próby | Zgodność |
|---|---|---|
| Wędrówka, krok 3: użytkownik może nie zauważyć akcji ukrytej w menu ⋮ | Uczestnik nie znalazł opcji sam, potrzebował podpowiedzi, gdzie jej szukać | potwierdzone |
| Wędrówka, krok 3: użytkownik najpierw szuka przycisku przy liście składników | Uczestnik szukał opcji dodania właśnie przy składnikach | potwierdzone |
| Heurystyka #6 (pokaż, zamiast zmuszać do pamiętania): problem poważny, funkcja niewidoczna | Najtrudniejsze według uczestnika: „znalezienie opcji, brak informacji o jej istnieniu”; ocena łatwości 2/5 | potwierdzone |
| Wędrówka zakładała, że użytkownik wie o istnieniu funkcji | Uczestnik nie wiedział, że funkcja istnieje, i przepisywał składniki ręcznie, przełączając się między kartami |  problem większy niż przewidywano |
| Kroki 5–8 i heurystyki #1, #3: wybór listy, składników i komunikat są czytelne | Po podpowiedzi uczestnik nie miał w tych krokach trudności |  potwierdzone |

**Wniosek:** próba potwierdziła główny problem z Zadania 1 – **odkrywalność** funkcji. Okazał się on poważniejszy, niż zakładała wędrówka: bez pomocy uczestnik nie ukończyłby zadania (czas 5:35, ukończenie z pomocą). Uzasadnia to poprawkę z heurystyki #6: widoczny przycisk „Dodaj do listy zakupów” przy sekcji „Składniki”. Wynik dotyczy jednej osoby i nie można go uogólniać na wszystkich użytkowników.

---

## 4. Test wyłącznie za pomocą klawiatury

### Metoda

- Zadanie wykonane w Chrome (1920×1080)
- Punkt startowy: strona główna po zalogowaniu (logowanie nie było częścią testu).
- Składniki dodawano do tymczasowej listy „test klawiatury”, usuniętej po teście.

### Przebieg

| Krok | Klawisze | Wynik |
|---|---|---|
| 1. Pole wyszukiwania | Tab, wpisanie „cookie” | Od razu podświetla się wyszukiwanie |
| 2. Karta przepisu | 9 x Tab, Enter | Karta jest linkiem, Enter otwiera przepis. |
| 3. Przycisk ⋮ | 6 x Tab, Enter |  Menu się otwiera. |
| 4. „Dodaj do listy” w menu | 4 x v, Enter |  Okno się otwiera, ale fokus zostaje na ⋮ **za oknem**. |
| 5. Wybór listy | Tab / Shift+Tab | **Nie da się wybrać listy.** Karty list nie przyjmują fokusu. Tab krąży tylko między „Anuluj” a „Pokaż wszystko”. |
| 6. Odznaczenie czekolady* | Tab, Spacja | Spacja na wierszu składnika przełącza zaznaczenie. |
| 7. „Dodaj do listy”* | 26 x Tab, Enter |  Składniki dodane, ale po zamknięciu okna fokus **ginie** (wraca na `body`). |
| 8. „Widok” w komunikacie* | Tab, Enter | Otwiera listę zakupów; na liście jest 11 składników, bez czekolady. Problem:  komunikat wyświetla się tylko przez kilak sekund. |
| Escape w menu ⋮ | Esc |  Menu się zamyka, fokus wraca na ⋮. |

\* Kroki 6–8 sprawdzono po obejściu blokady z kroku 5 jednym kliknięciem myszą w kartę listy.

---

## 5. Automatyczna kontrola dostępności – axe

### Konfiguracja

| | |
|---|---|
| Narzędzie | **axe-core 4.14.1** (silnik axe DevTools), uruchomiony skryptem w Chrome |
| Reguły | WCAG 2.0/2.1 poziom A i AA + dobre praktyki (`best-practice`) |
| Aplikacja | Mealie (lokalny obraz `mealie:dev`), motyw jasny, rozdzielczość 1920×1080 |
| Przebadane ekrany | logowanie, wyniki wyszukiwania, strona przepisu, menu ⋮, okno wyboru listy, okno wyboru składników, lista zakupów |

Surowe wyniki: [axe_wyniki.json](axe_wyniki.json).

### Wyniki

| Reguła axe | Gdzie | Liczba elementów* |
|---|---|---|
| `label` – pole formularza bez etykiety | checkboxy składników na stronie przepisu i w oknie wyboru składników | 60 |
| `button-name` – przycisk bez nazwy | przyciski z samą ikoną: ☰, ulubione, oś czasu, edycja, **⋮**, „Zaznacz/Odznacz wszystko” | 50 |
| `aria-allowed-attr` – niedozwolony atrybut ARIA | elementy otwierające menu (`aria-expanded` na `div`) | 8 |
| `aria-required-children` – błędna struktura listy | menu boczne (lista zawiera bezpośrednio linki) | 6 |
| `image-alt` – obraz bez tekstu alternatywnego | zdjęcie przepisu | 5 |
| `aria-tooltip-name` – podpowiedź bez nazwy | puste podpowiedzi (tooltipy) przy przyciskach ikonowych | 92 |
| `color-contrast` – za niski kontrast | biały tekst na pomarańczowym tle: nazwa „Mealie”, nagłówki sekcji instrukcji, tytuł okna dialogowego (2,76:1 zamiast 4,5:1) | 15 |
| `html-has-lang` – brak języka strony | element `<html>` na każdej stronie | 7 |
| `link-name` – link bez nazwy | logo prowadzące do strony głównej | 6 |
| `aria-dialog-name` – okno dialogowe bez nazwy | okna „Dodaj do listy” i wyboru składników | |
| `label-title-only` – pole bez widocznej etykiety | pole wyszukiwania w pasku górnym | |
| `page-has-heading-one` – brak nagłówka `h1` | większość ekranów | |
| `landmark-no-duplicate-banner`, `landmark-unique` | dwa elementy `banner` przy otwartym oknie dialogowym | |
| `region` | pozycje menu ⋮ poza obszarami strony (landmarkami) | |
| `empty-heading` – pusty nagłówek | strona listy zakupów | |

\* Suma ze wszystkich przebadanych ekranów; te same elementy (np. pasek górny) powtarzają się na kolejnych ekranach.

### Wpływ na badane zadanie

- **Krok 3 (menu ⋮)** – przycisk nie ma nazwy, więc czytnik ekranu odczyta go jako „przycisk”. Osoba niewidoma nie wie, że kryje się tam „Dodaj do listy”. To pogłębia problem wskazany w heurystyce #6.
- **Krok 6 (wybór składników)** – checkboxy nie są powiązane z nazwą składnika. Czytnik ekranu odczyta „pole wyboru, zaznaczone” bez informacji, którego składnika dotyczy. Odznaczenie czekolady staje się zgadywaniem.
- **Okna dialogowe** nie mają nazwy, więc po ich otwarciu użytkownik czytnika nie dowie się, gdzie jest.
- **Kontrast** pomarańczowych nagłówków utrudnia czytanie osobom słabowidzącym i w trudnych warunkach (np. ostre światło).
- Brak `lang` sprawia, że czytnik może czytać polski tekst z angielską wymową.

### Ograniczenia

- Narzędzie automatyczne wykrywa tylko część problemów. Nie oceni np. kolejności fokusu, pułapek klawiatury ani czytelności komunikatów. Te elementy sprawdza kontrola ręczna z punktu 4.
- Komunikat „Pomyślnie dodano do listy” nie został przebadany, bo znika po kilku sekundach.

---

## 6. Porównanie kontroli ręcznej i narzędziowej

| Problem | Kontrola ręczna (klawiatura) | axe |
|---|---|---|
| Karty list w oknie „Dodaj do listy” niedostępne z klawiatury – **blokuje zadanie** | wykryty | niewykryty |
| Fokus nie przechodzi do otwartego okna i ginie po jego zamknięciu |  wykryty | niewykryty |
| Słabo widoczny fokus na przyciskach ikonowych |  wykryty |  niewykryty |
| Komunikat o dodaniu znika po kilku sekundach |  wykryty | niewykryty |
| Checkboxy składników bez etykiety |  wykryty (podwójny przystanek, pole bez nazwy) |  `label` |
| Przyciski ikonowe bez nazwy (np. ⋮) | ️ widoczne tylko w zapisie fokusu; osoba widząca rozpoznaje ikonę |  `button-name` |
| Za niski kontrast tekstu na pomarańczowym tle |  nieoceniany |  `color-contrast` |
| Brak `alt`, brak `lang`, błędy ARIA, nagłówki, landmarki | niewidoczne podczas obsługi |  11 reguł |

### Wnioski

- Metody się uzupełniają: wspólny jest tylko problem z checkboxami bez etykiety.
- axe zgłosił więcej problemów (15 reguł, kilkaset elementów), ale głównie w kodzie: brakujące nazwy, atrybuty ARIA, kontrast. Najbardziej dotykają one osób z czytnikiem ekranu lub słabowidzących.
- Kontrola ręczna znalazła mniej problemów, ale wykryła jedyny, który uniemożliwia ukończenie zadania: niedostępne karty list. axe go nie zgłosił, bo `div` z obsługą kliknięcia nie łamie żadnej reguły, którą da się sprawdzić automatycznie.
- Narzędzie nie ocenia też zachowania interfejsu w czasie: kolejności i przenoszenia fokusu, jego widoczności ani czasu wyświetlania komunikatu.
- Wynik „brak błędów w axe” nie oznacza więc dostępności. Narzędzie dobrze nadaje się do szybkiego, powtarzalnego sprawdzania kodu, a test ręczny jest potrzebny, żeby potwierdzić, że zadanie da się faktycznie wykonać.
