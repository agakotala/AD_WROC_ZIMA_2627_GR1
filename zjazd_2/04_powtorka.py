# Program jest grą polegającą na zgadywaniu liczby od 1 do 10.
# Komputer losuje liczbę, którą użytkownik musi odgadnąć.
# Program sprawdza poprawność wprowadzanych danych,
# obsługuje błędy oraz odrzuca liczby spoza dozwolonego zakresu.
# Gra trwa do momentu odgadnięcia prawidłowej liczby.
# Dodatkowo ustawiamy ziarno generatora pseudolosowego,
# aby uzyskać powtarzalność wyników podczas testowania programu.


# import to słowo kluczowe służące do importowania modułów.
#
# Moduł zawiera przygotowany wcześniej kod, np. funkcje,
# zmienne lub klasy, z których możemy korzystać.
# Dzięki modułom nie musimy samodzielnie tworzyć wszystkich
# potrzebnych funkcji od początku.
#
# random jest modułem należącym do biblioteki standardowej Pythona.
# Nazwa random oznacza po angielsku "losowy".
#
# Moduł umożliwia m.in. losowanie liczb, wybieranie losowych
# elementów z listy oraz mieszanie kolejności elementów.
#
# Nie musimy instalować modułu random za pomocą pip,
# ponieważ jest on częścią standardowej instalacji Pythona.
import random


# random.seed() ustawia ziarno generatora liczb pseudolosowych.

# Komputer wykorzystuje algorytm matematyczny do generowania
# wartości, które zachowują się podobnie do wartości losowych.
# Takie wartości nazywamy pseudolosowymi.

# Kropka "." umożliwia dostęp do funkcji znajdującej się
# wewnątrz wcześniej zaimportowanego modułu.

# seed to nazwa funkcji, która ustawia stan generatora.

# Nawiasy okrągłe oznaczają wywołanie funkcji.
# Liczba 42 jest argumentem przekazywanym do funkcji seed().

# Ustawienie ziarna powoduje, że generator rozpoczyna działanie
# od określonego stanu.

# Jeżeli ponownie uruchomimy program w tym samym środowisku
# z identycznym ziarnem i taką samą kolejnością losowań,
# otrzymamy tę samą sekwencję liczb pseudolosowych.

# Jest to szczególnie przydatne podczas testowania programów,
# ponieważ pozwala wielokrotnie odtworzyć te same wyniki.

# Liczba 42 jest dowolnie wybraną wartością ziarna.
# Nie oznacza, że komputer wylosuje liczbę 42.
random.seed(42) #ziarno losowości, ponowne uruchomienie programu wylosuje ta sama liczbe, powtarzalnosc wynikow


# tajna to nazwa zmiennej przechowującej wylosowaną liczbę.
# Operator "=" przypisuje wynik działania funkcji do zmiennej.

# random jest nazwą wcześniej zaimportowanego modułu.
# Kropka "." pozwala odwołać się do funkcji z tego modułu.

# randint() jest funkcją losującą liczbę całkowitą.
# Nazwa pochodzi od słów random integer, czyli losowa
# liczba całkowita.

# Funkcja przyjmuje dwa argumenty oddzielone przecinkiem.
# Pierwszy argument, czyli 1, oznacza dolną granicę losowania.
# Drugi argument, czyli 10, oznacza górną granicę losowania.

# W przypadku randint() obie granice są uwzględniane.
# Możemy więc wylosować zarówno liczbę 1, jak i liczbę 10.

# Jest to różnica w stosunku do range(), gdzie druga granica
# nie jest uwzględniana.

# range(1, 10) obejmuje liczby od 1 do 9.
# randint(1, 10) losuje jedną liczbę od 1 do 10 włącznie.

# Wylosowana liczba zostaje przypisana do zmiennej tajna.

# Losowanie znajduje się przed pętlą while, dlatego odbywa się
# tylko raz podczas uruchomienia programu.
# Użytkownik przez całą grę zgaduje tę samą liczbę.
tajna = random.randint(1, 10)


# while tworzy pętlę wykonującą instrukcje tak długo,
# jak długo podany warunek jest prawdziwy.

# True to wartość logiczna oznaczająca prawdę.
# Ponieważ warunek jest zawsze prawdziwy, pętla może wykonywać
# się bez ograniczenia liczby powtórzeń.

# Zakończymy ją za pomocą instrukcji break, kiedy użytkownik
# odgadnie prawidłową liczbę.

# Dwukropek rozpoczyna blok instrukcji pętli.
# Wcięcia określają, które instrukcje należą do tego bloku.
while True:

    # try oznacza "spróbuj".
    # Jest częścią konstrukcji służącej do obsługi wyjątków.

    # Wyjątek jest informacją o wyjątkowej sytuacji występującej
    # podczas wykonywania programu, np. o błędnej wartości.

    # Wewnątrz bloku try umieszczamy instrukcje,
    # podczas których może wystąpić określony wyjątek.

    # Jeżeli instrukcje wykonają się prawidłowo,
    # blok except zostanie pominięty.

    # Jeżeli wystąpi obsługiwany wyjątek, Python przejdzie
    # do odpowiedniego bloku except.

    # Dwukropek rozpoczyna blok instrukcji try.
    try:

        # proba to zmienna przechowująca aktualną odpowiedź użytkownika.

        # Operator "=" przypisuje wynik działania funkcji
        # do zmiennej proba.

        # input() wyświetla komunikat zapisany w cudzysłowie
        # i oczekuje na wpisanie danych przez użytkownika.

        # Cudzysłowy oznaczają napis, czyli wartość typu str.
        # Funkcja input() zawsze zwraca dane jako tekst.

        # int() próbuje zamienić otrzymany tekst na liczbę całkowitą.

        # Funkcje są zagnieżdżone, dlatego najpierw wykonuje się
        # input(), a następnie int().

        # Przykładowo:
        # int("5") zwróci liczbę 5.
        # int("-3") zwróci liczbę -3.
        # int("abc") spowoduje wyjątek ValueError.
        # int("2.5") również spowoduje wyjątek ValueError.

        # Jeżeli konwersja zakończy się powodzeniem,
        # wynik zostanie przypisany do zmiennej proba.

        # Jeżeli wystąpi ValueError, Python przerwie wykonywanie
        # bloku try i przejdzie do bloku except ValueError.

        # Dodatkowe wcięcie oznacza, że instrukcja znajduje się
        # zarówno wewnątrz pętli while, jak i wewnątrz bloku try.
        proba = int(input("zgadnij liczbe od 1 do 10 "))

    # except oznacza obsługę wyjątku występującego w bloku try.

    # ValueError jest nazwą wbudowanego wyjątku Pythona.
    # Value oznacza wartość, natomiast error oznacza błąd.

    # ValueError występuje m.in. wtedy, gdy funkcja otrzyma
    # wartość, której nie potrafi poprawnie przetworzyć.

    # W tym przypadku może wystąpić podczas próby zamiany
    # tekstu "abc" na liczbę całkowitą za pomocą int().

    # except ValueError oznacza, że obsługujemy konkretnie
    # wyjątek ValueError, a nie wszystkie możliwe wyjątki.

    # except posiada takie samo wcięcie jak try,
    # ponieważ obie instrukcje tworzą jedną konstrukcję.
    # Dwukropek rozpoczyna blok obsługi wyjątku.
    except ValueError:

        # Jeżeli wystąpi wyjątek ValueError, wyświetlamy
        # użytkownikowi czytelny komunikat o błędzie.

        # Funkcja print() otrzymuje tekst zapisany w cudzysłowie
        # jako argument i wyświetla go na ekranie.

        # Dzięki obsłudze wyjątku program nie musi kończyć działania
        # po wpisaniu przez użytkownika nieprawidłowej wartości.
        print("Błąd! podaj liczbę, a nie tekst!")

        # continue powoduje pominięcie pozostałych instrukcji
        # aktualnego obiegu pętli i rozpoczęcie kolejnego.

        # Program wróci do początku pętli while True
        # i ponownie poprosi użytkownika o podanie liczby.

        # Jest to konieczne, ponieważ nie udało się przypisać
        # poprawnej nowej wartości do zmiennej proba.

        # Bez continue program próbowałby wykonywać dalsze
        # instrukcje wykorzystujące zmienną proba.

        # Różnica pomiędzy continue i break:
        # continue kończy tylko aktualny obieg pętli.
        # break kończy całą pętlę.
        continue

    # if oznacza "jeżeli" i rozpoczyna instrukcję warunkową.

    # Operator "<" oznacza "mniejsze niż".
    # Sprawdzamy, czy liczba podana przez użytkownika
    # jest mniejsza od 1.

    # Samo poprawne wykonanie int() nie gwarantuje,
    # że użytkownik podał liczbę z odpowiedniego zakresu.
    # Funkcja int() poprawnie zamieni również tekst "-5" na -5.

    # Dlatego dodatkowo sprawdzamy wartość liczbową.

    # Warunek proba < 1 będzie prawdziwy dla wszystkich
    # liczb ujemnych oraz dla liczby 0.

    # Dwukropek rozpoczyna blok instrukcji wykonywanych
    # wtedy, gdy warunek jest prawdziwy.
    if proba < 1:

        # Wyświetlamy komunikat informujący użytkownika,
        # że podana wartość jest nieprawidłowa.

        # Komunikat zostanie wyświetlony również dla liczby 0.
        # Należy pamiętać, że 0 nie jest liczbą ujemną,
        # lecz nadal znajduje się poza dozwolonym zakresem.
        print("Nie można użyć wartości ujemnej. Podaj prawidłową wartość")

        # Pomijamy pozostałe instrukcje aktualnego obiegu pętli.
        # Program wraca do początku while True i ponownie
        # prosi użytkownika o podanie liczby.

        # Dzięki temu niepoprawna wartość nie zostanie
        # porównana z wylosowaną liczbą tajna.
        continue

    # Sprawdzamy kolejny warunek za pomocą instrukcji if.

    # Operator ">" oznacza "większe niż".
    # Sprawdzamy, czy wartość zmiennej proba jest większa od 10.

    # Przykładowo:
    # 11 > 10 daje True.
    # 20 > 10 daje True.
    # 10 > 10 daje False.

    # Na tym etapie liczba jest już większa lub równa 1,
    # ponieważ wartości mniejsze zostały wcześniej odrzucone.
    if proba > 10:

        # Wyświetlamy komunikat informujący użytkownika,
        # że przekroczył górną granicę dozwolonego zakresu.
        print("Nie można podać wartości większej niż 10. Podaj prawidłową wartość")

        # Przechodzimy do kolejnego obiegu pętli.
        # Użytkownik ponownie będzie musiał podać liczbę.
        # Pozostałe instrukcje aktualnego obiegu zostaną pominięte.
        continue

    # Na tym etapie wiemy już, że użytkownik podał liczbę całkowitą
    # znajdującą się w dozwolonym zakresie od 1 do 10.

    # Operator "==" służy do porównywania dwóch wartości.
    # Sprawdza, czy wartości po obu stronach są sobie równe.

    # proba przechowuje liczbę podaną przez użytkownika.
    # tajna przechowuje liczbę wylosowaną przez komputer.

    # Jeżeli obie wartości są identyczne, porównanie zwróci True.
    # Jeżeli są różne, porównanie zwróci False.

    # Operator "=" przypisuje wartość.
    # Operator "==" sprawdza równość wartości.
    if proba == tajna:

        # Wyświetlamy komunikat informujący użytkownika,
        # że udało mu się odgadnąć prawidłową liczbę.

        # Pojedyncze cudzysłowy, czyli apostrofy '',
        # również służą do zapisywania wartości tekstowych.

        # print('brawo') oraz print("brawo")
        # działają w tym przypadku identycznie.
        print('brawo')

        # break natychmiast przerywa najbliższą pętlę.
        # Pomimo że warunek while True nadal jest prawdziwy,
        # pętla zostanie zakończona.

        # Ponieważ za pętlą nie ma już innych instrukcji,
        # program zakończy swoje działanie.
        break

    # else oznacza "w przeciwnym razie".
    # Odnosi się do bezpośrednio poprzedzającej instrukcji if,
    # czyli if proba == tajna.

    # Ten blok zostanie wykonany, jeżeli użytkownik podał
    # poprawną liczbę z zakresu od 1 do 10, ale nie odgadł
    # liczby wylosowanej przez komputer.

    # Po else nie zapisujemy dodatkowego warunku.
    else:

        # Wyświetlamy komunikat zachęcający użytkownika
        # do ponownego odgadnięcia liczby.

        # Jest to ostatnia instrukcja wewnątrz pętli,
        # dlatego nie musimy dodatkowo używać continue.

        # Program automatycznie wróci do początku pętli while.
        # Wartość zmiennej tajna nie zmieni się, ponieważ
        # losowanie odbyło się przed rozpoczęciem pętli.
        print("jeszcze raz")