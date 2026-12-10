# Zadanie 1. Wędrówka poznawcza i ocena heurystyczna

**Badane zadanie:** dodanie składników przepisu do listy zakupów.

---

## 1. Persona, user story, entry point

### Persona

- Kasia, 29 lat, księgowa, pracuje na pełen etat, mieszka z partnerem.
- Cel: zaplanować posiłki na tydzień i zrobić zakupy raz w tygodniu.
- Potrzeby: szybko przygotować listę zakupów na podstawie zapisanych przepisów.
- Problemy: mało czasu, zakupy robi z telefonu w sklepie.
- Obawy: że zapomni któregoś składnika albo kupi coś, co już ma w domu.

### User story

**Jako** osoba robiąca cotygodniowe zakupy **chcę** dodać składniki wybranego przepisu do listy zakupów, **żeby** nie przepisywać ich ręcznie i niczego nie zapomnieć.

### Entry point

Strona główna Mealie po zalogowaniu. Założenie: w systemie istnieje przepis oraz co najmniej jedna lista zakupów użytkownika.

---

## 2. Wędrówka poznawcza

Pytania przy każdym kroku:

- **P1** – Czy użytkownik samodzielnie próbując jest w stanie osiągnąć zamierzony efekt?
- **P2** – Czy użytkownik zauważy, że dostępna jest właściwa akcja?
- **P3** – Czy użytkownik będzie w stanie przewidzieć efekt akcji?
- **P4** – Czy po wykonaniu akcji użytkownik zostanie poinformowany o postępie/statusie?

### Krok 1. Wyszukanie przepisu

**Akcja:** wpisanie nazwy przepisu w pole wyszukiwania na stronie głównej.

![Krok 1](img/krok1_wyszukiwanie.png)

| Pytanie | Odpowiedź |
|---|---|
| P1 | Tak – wyszukiwanie jest typowym pierwszym krokiem. |
| P2 | Tak – pole wyszukiwania jest widoczne u góry strony. |
| P3 | Tak – standardowy wzorzec wyszukiwarki. |
| P4 | Tak – lista kart przepisów filtruje się na bieżąco. |

### Krok 2. Otwarcie przepisu

**Akcja:** kliknięcie karty przepisu.

![Krok 2](img/krok2_przepis.png)

| Pytanie | Odpowiedź |
|---|---|
| P1 | Tak. |
| P2 | Tak – karta ze zdjęciem i nazwą jest oczywistym elementem klikalnym. |
| P3 | Tak – oczekiwane jest otwarcie szczegółów przepisu. |
| P4 | Tak – wyświetla się strona przepisu z listą składników. |

### Krok 3. Otwarcie menu akcji przepisu

**Akcja:** kliknięcie ikony trzech kropek (⋮) na pasku akcji przepisu.

![Krok 3](img/krok3_menu.png)

| Pytanie | Odpowiedź |
|---|---|
| P1 | Częściowo – użytkownik najpierw szuka przycisku przy liście składników, gdzie go nie ma. |
| P2 | **Nie zawsze** – akcja jest ukryta w menu, ikona ⋮ nie sugeruje „zakupów”. |
| P3 | Częściowo – wiadomo, że otworzy się menu, ale nie wiadomo z jakimi opcjami. |
| P4 | Tak – menu rozwija się natychmiast. |

### Krok 4. Wybór opcji „Dodaj do listy”

**Akcja:** kliknięcie pozycji „Dodaj do listy” (ikona koszyka) w menu.

![Krok 4](img/krok4_dodaj_do_listy.png)

| Pytanie | Odpowiedź |
|---|---|
| P1 | Tak. |
| P2 | Tak – pozycja ma ikonę koszyka i czytelną etykietę. |
| P3 | Częściowo – etykieta nie mówi, że chodzi o listę **zakupów**. |
| P4 | Tak – otwiera się panel wyboru listy. |

### Krok 5. Wybór listy zakupów

**Akcja:** kliknięcie nazwy listy w panelu „Dodaj do listy”.

![Krok 5](img/krok5_wybor_listy.png)

| Pytanie | Odpowiedź |
|---|---|
| P1 | Tak, o ile użytkownik ma własną listę. Domyślnie widać tylko listy użytkownika – listy domowników wymagają zaznaczenia „Pokaż wszystko”. |
| P2 | Tak – listy wyświetlane są jako karty. |
| P3 | Częściowo – nie wiadomo, czy kliknięcie od razu doda składniki, czy otworzy kolejny krok. |
| P4 | Tak – otwiera się okno z listą składników. |

### Krok 6. Przegląd i wybór składników

**Akcja:** odznaczenie składników, które użytkownik już ma (opcjonalnie „Zaznacz/Odznacz wszystko”).

![Krok 6](img/krok6_skladniki.png)

| Pytanie | Odpowiedź |
|---|---|
| P1 | Tak. |
| P2 | Tak – każdy składnik ma pole wyboru, domyślnie zaznaczone (poza produktami oznaczonymi jako „na stanie”). |
| P3 | Tak – checkboxy jasno komunikują wybór. |
| P4 | Tak – stan checkboxa zmienia się po kliknięciu. |

### Krok 7. Zatwierdzenie

**Akcja:** kliknięcie przycisku „Dodaj do listy”.

![Krok 7](img/krok7_zatwierdzenie.png)

| Pytanie | Odpowiedź |
|---|---|
| P1 | Tak. |
| P2 | Tak – przycisk główny w stopce okna. |
| P3 | Tak. |
| P4 | Tak – komunikat „Pomyślnie dodano do listy” z przyciskiem „Zobacz”. |

---

## 3. Ostatni krok – osiągnięcie celu

**Akcja:** kliknięcie „Zobacz” w komunikacie → otwiera się lista zakupów z dodanymi składnikami.

![Krok 8](img/krok8_lista_zakupow.png)

| Pytanie | Odpowiedź |
|---|---|
| Czy użytkownik osiągnął swój cel? | Tak – składniki są na liście zakupów, pogrupowane i z ilościami. |
| Czy użytkownik wie, że osiągnął cel? | Tak, jeśli zdąży kliknąć „Zobacz” lub otworzy listę ręcznie. Sam komunikat znika po kilku sekundach i nie podaje liczby dodanych pozycji. |

---

## 4. Ocena heurystyczna

Wybrane heurystyki Nielsena:

1. **#1 Pokazuj status systemu**
2. **#3 Daj użytkownikowi pełną kontrolę**
3. **#6 Pokaż, zamiast zmuszać do pamiętania**

Skala istotności (Nielsen): 0 – brak problemu, 1 – kosmetyczny, 2 – drobny, 3 – poważny, 4 – krytyczny.

---

## 5. Analiza heurystyk

### #1 Pokazuj status systemu

| | |
|---|---|
| **Miejsce** | Krok 7 – komunikat po dodaniu składników. |
| **Spełniona / naruszona** | Spełniona częściowo. Jest komunikat sukcesu/błędu i skrót „Zobacz”, ale brak informacji, ile pozycji i do której listy dodano; komunikat znika automatycznie. |
| **Wpływ** | Użytkownik nie ma pewności, czy dodano wszystkie zaznaczone składniki; aby to sprawdzić, musi przejść do listy. |
| **Poprawa** | Treść typu „Dodano 8 składników do listy *Zakupy tygodniowe*”; dłuższy czas wyświetlania komunikatu. |

### #3 Daj użytkownikowi pełną kontrolę

| | |
|---|---|
| **Miejsce** | Krok 5 – wybór jednej z wielu list zakupów; krok 6 – wybór składników do dodania; krok 8 – edycja pozycji na liście. |
| **Spełniona / naruszona** | Spełniona. Użytkownik może mieć wiele list i sam decyduje, do której dodaje składniki. Może odznaczyć zbędne składniki pojedynczo lub zbiorczo („Zaznacz/Odznacz wszystko”), a każdy krok przerwać przyciskiem „Anuluj”. Na liście może edytować każdą pozycję (ikona ołówka), zmieniać kolejność, dopisywać własne pozycje i zmieniać liczbę porcji przepisu (−/+). Brakuje jedynie szybkiego cofnięcia całego dodania. |
| **Wpływ** | Użytkownik dopasowuje listę do swoich potrzeb, np. osobna lista na każdy sklep, pominięcie produktów, które ma w domu, poprawienie ilości. Błędne dodanie trzeba jednak poprawiać ręcznie na liście. |
| **Poprawa** | Przycisk „Cofnij” w komunikacie po dodaniu; możliwość zmiany liczby porcji już w oknie wyboru składników. |

### #6 Pokaż, zamiast zmuszać do pamiętania

| | |
|---|---|
| **Miejsce** | Krok 3 – akcja „Dodaj do listy” ukryta w menu ⋮; krok 5 – listy domowników ukryte za „Pokaż wszystko”. |
| **Spełniona / naruszona** | Naruszona. Użytkownik musi pamiętać, gdzie jest funkcja; nie ma jej przy sekcji składników, gdzie jest naturalnie szukana. |
| **Wpływ** | Nowy użytkownik może nie odnaleźć funkcji i przepisywać składniki ręcznie; przy braku własnej listy widzi „Nie znaleziono list zakupów”, mimo że listy domowe istnieją. |
| **Poprawa** | Widoczny przycisk „Dodaj do listy zakupów” (ikona koszyka) w nagłówku sekcji „Składniki”; przy braku własnych list automatycznie pokazywać listy domowe lub przycisk „Utwórz listę”. |

---

## 6. Wnioski

- Zadanie da się wykonać w 7 krokach, a sam proces (wybór listy → wybór składników → potwierdzenie) jest czytelny.
- Największą barierą jest **odkrywalność** – kluczowa funkcja jest ukryta w menu ⋮ (heurystyka #6, istotność 3).
- Mocną stroną jest kontrola użytkownika: wiele list, wybór składników do dodania i pełna edycja pozycji na liście (#3); brakuje tylko szybkiego „Cofnij”.
- Informacja zwrotna jest obecna, lecz mało konkretna (#1).
- Priorytet poprawek: 1) widoczny przycisk przy składnikach, 2) przycisk „Cofnij” po dodaniu, 3) bardziej szczegółowy komunikat sukcesu.
