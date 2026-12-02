# Program jest grą polegającą na zgadywaniu liczby od 1 do 100.
# Komputer losuje liczbę, a użytkownik próbuje ją odgadnąć.
# Po każdej nieudanej próbie program informuje, czy podana
# liczba jest za mała, czy za duża.
# Program zlicza próby użytkownika, a po odgadnięciu liczby
# wyświetla informację o liczbie wykonanych prób.

# import jest słowem kluczowym służącym do importowania modułów.

# Moduł to jednostka zawierająca kod, np. gotowe funkcje, z których możemy korzystać we własnym programie.

# random jest modułem należącym do biblioteki standardowej Pythona.
# Zawiera funkcje związane z generowaniem wartości pseudolosowych.

# Nie musimy instalować modułu random, ponieważ jest on dostępny w standardowej instalacji Pythona.

# Po zaimportowaniu modułu możemy korzystać z jego funkcji, zapisując nazwę modułu, kropkę oraz nazwę funkcji.
import random


# tajna to zmienna przechowująca liczbę wylosowaną przez komputer.

# Operator "=" przypisuje wynik działania funkcji do zmiennej.

# random to nazwa wcześniej zaimportowanego modułu.
# Kropka "." umożliwia dostęp do funkcji tego modułu.

# randint() służy do losowania liczby całkowitej.
# Nazwa pochodzi od słów random integer.

# Funkcja przyjmuje dwa argumenty umieszczone w nawiasach.
# Przecinek oddziela pierwszy argument od drugiego.

# Pierwszy argument, czyli 1, oznacza dolną granicę losowania.
# Drugi argument, czyli 100, oznacza górną granicę losowania.

# Obie granice są uwzględniane, dlatego można wylosować zarówno liczbę 1, jak i liczbę 100.

# W przeciwieństwie do poprzedniego programu nie ustawiamy
# konkretnego ziarna generatora za pomocą random.seed().
# Przy ponownym uruchomieniu programu możemy więc
# otrzymać inną liczbę, choć wynik może się przypadkowo powtórzyć.

# Losowanie wykonujemy przed rozpoczęciem pętli,
# aby użytkownik przez całą grę zgadywał tę samą liczbę.
tajna = random.randint(1, 100)


# licznik to zmienna przechowująca liczbę prób użytkownika.

# Operator "=" przypisuje początkową wartość 0 do zmiennej.
# Liczba 0 jest wartością typu int, czyli liczbą całkowitą.

# Rozpoczynamy od 0, ponieważ użytkownik nie wykonał jeszcze żadnej próby odgadnięcia liczby.

# Licznik jest tworzony przed rozpoczęciem pętli.
# Gdybyśmy przypisywali wartość 0 podczas każdego obiegu pętli,
# licznik byłby ciągle zerowany i nie zliczałby wszystkich prób.
licznik = 0


# while oznacza "dopóki" i tworzy pętlę warunkową.
# Pętla wykonuje instrukcje tak długo, jak długo jej warunek jest prawdziwy.

# True jest wartością logiczną oznaczającą prawdę.
# Ponieważ warunek jest zawsze prawdziwy, pętla nie posiada
# ustalonego z góry limitu powtórzeń.

# Użytkownik będzie mógł zgadywać tak długo, aż poda prawidłową odpowiedź.

# Do zakończenia pętli wykorzystamy instrukcję break.
# Dwukropek rozpoczyna blok instrukcji należących do pętli.
while True:

    # proba to zmienna przechowująca aktualną odpowiedź użytkownika.

    # Operator "=" przypisuje wynik wyrażenia po prawej stronie do zmiennej znajdującej się po lewej stronie.

    # input() służy do pobierania danych od użytkownika.
    # Tekst zapisany w cudzysłowie jest argumentem funkcji.

    # Funkcja wyświetli komunikat i poczeka, aż użytkownik
    # wpisze odpowiedź oraz zatwierdzi ją klawiszem Enter.

    # input() zawsze zwraca tekst, czyli wartość typu str.

    # int() służy do zamiany odpowiedniej wartości na liczbę całkowitą.

    # Funkcje wykonują się tutaj od środka.
    # Najpierw input() pobiera odpowiedź użytkownika, a następnie int() zamienia ją na liczbę całkowitą.

    # Przykładowo:
    # Użytkownik wpisuje 50.
    # input() zwraca tekst "50".
    # int("50") zwraca liczbę całkowitą 50.
    # Zmienna proba otrzymuje wartość 50.

    # Konwersja jest potrzebna, ponieważ będziemy porównywać odpowiedź użytkownika z wylosowaną liczbą.
    proba = int(input("Zgadnij liczbę od 1 do 100: "))

    # Operator "+=" oznacza dodawanie i przypisanie.

    # Jest skróconą wersją zapisu:
    # licznik = licznik + 1

    # Znak "+" oznacza dodawanie.
    # Znak "=" jest związany z przypisywaniem wartości.

    # Python pobiera aktualną wartość zmiennej licznik, dodaje do niej 1, a następnie przypisuje wynik ponownie do tej samej zmiennej.

    # Przed pierwszą próbą licznik wynosi 0.
    # Po pierwszej próbie wynosi 1.
    # Po drugiej próbie wynosi 2.
    # Po trzeciej próbie wynosi 3.

    # Licznik zwiększamy po poprawnym odczytaniu odpowiedzi, ale przed sprawdzeniem, czy odpowiedź jest prawidłowa.

    # Dzięki temu zostanie uwzględniona również ostatnia próba, podczas której użytkownik odgadnie liczbę.

    # Instrukcja znajduje się wewnątrz pętli, dlatego zostanie wykonana podczas każdego obiegu, jeśli int() zadziała poprawnie.
    licznik += 1 #lub licznik = licznik + 1

    # if oznacza "jeżeli" i rozpoczyna instrukcję warunkową.

    # Operator "<" oznacza "mniejsze niż".
    # Porównujemy liczbę podaną przez użytkownika,
    # przechowywaną w zmiennej proba, z wylosowaną liczbą,
    # przechowywaną w zmiennej tajna.

    # Jeżeli proba = 30, a tajna = 50, porównanie 30 < 50 zwróci True.

    # Oznacza to, że użytkownik podał zbyt małą liczbę.

    # Dwukropek rozpoczyna blok instrukcji wykonywanych, gdy warunek jest prawdziwy.
    if proba < tajna:

        # Funkcja print() wyświetla komunikat informujący, że liczba podana przez użytkownika jest za mała.

        # Użytkownik otrzymuje podpowiedź, że powinien spróbować podać większą liczbę.

        # Jeżeli warunek if został spełniony, Python pominie odpowiadające mu bloki elif oraz else.

        # Następnie rozpocznie kolejny obieg pętli while.
        print("Za mała! Spróbuj jeszcze raz!")

    # elif jest skrótem od "else if", czyli "w przeciwnym razie, jeżeli".

    # Warunek elif zostanie sprawdzony tylko wtedy, gdy poprzedni warunek if był fałszywy.

    # Operator ">" oznacza "większe niż".
    # Sprawdzamy, czy liczba podana przez użytkownika
    # jest większa od liczby wylosowanej przez komputer.

    # Jeżeli proba = 70, a tajna = 50, porównanie 70 > 50 zwróci True.

    # Oznacza to, że użytkownik podał zbyt dużą liczbę.

    # elif musi posiadać takie samo wcięcie jak if, ponieważ należy do tej samej konstrukcji warunkowej.
    elif proba > tajna:

        # Wyświetlamy komunikat informujący użytkownika, że podana liczba jest za duża.

        # Użytkownik otrzymuje podpowiedź, że powinien spróbować podać mniejszą liczbę.

        # Nstępnie program rozpocznie kolejny obieg pętli.
        print("Za duża! Spróbuj jeszcze raz!")

    # else oznacza "w przeciwnym razie".

    # Ten blok zostanie wykonany, jeżeli wcześniejszy warunek if oraz warunek elif były fałszywe.

    # Oznacza to, że liczba użytkownika nie jest ani mniejsza,
    # ani większa od wylosowanej liczby.

    # Ponieważ porównujemy liczby całkowite, pozostaje tylko
    # jedna możliwość: obie liczby są sobie równe.

    # Nie musimy więc zapisywać dodatkowego warunku
    # elif proba == tajna.

    # Wystarczy instrukcja else, po której zapisujemy dwukropek.
    else:

        # print() służy do wyświetlania informacji na ekranie.

        # Litera f znajdująca się przed cudzysłowem oznacza
        # f-string, czyli formatowany napis.

        # F-string pozwala umieszczać wartości zmiennych
        # bezpośrednio wewnątrz tekstu.

        # Nawiasy klamrowe {} wskazują miejsce, w którym Python
        # powinien wstawić wartość zmiennej lub wynik wyrażenia.

        # {licznik} zostanie zastąpione aktualną wartością
        # zmiennej licznik, czyli liczbą wykonanych prób.

        # Jeżeli licznik wynosi 5, zostanie wyświetlony napis:
        # Brawo! Zgadłeś za 5 razem!

        # Bez litery f przed cudzysłowem Python potraktowałby
        # {licznik} jako zwykły tekst i nie wstawiłby wartości zmiennej.
        print(f"Brawo! Zgadłeś za {licznik} razem!")

        # break powoduje natychmiastowe zakończenie pętli while.

        # Użytkownik odgadł prawidłową liczbę,
        # dlatego nie ma potrzeby wykonywania kolejnych prób.

        # Ponieważ za pętlą nie znajdują się inne instrukcje,
        # program zakończy swoje działanie.
        break


# Program nie posiada obsługi wyjątków try-except.
# Wpisanie tekstu, którego nie można zamienić na liczbę całkowitą,
# spowoduje wystąpienie wyjątku ValueError.

# Program nie sprawdza również, czy liczba podana przez użytkownika
# znajduje się w zakresie od 1 do 100.
# Podanie np. liczby -5 lub 200 również zwiększy licznik prób.