# Program pobiera od użytkownika jego wiek i na jego podstawie
# przypisuje użytkownika do odpowiedniej kategorii wiekowej.
# Jeżeli użytkownik poda liczbę ujemną, program wyświetli
# komunikat o błędzie i ponownie poprosi o podanie wieku.


# while oznacza "dopóki" i służy do tworzenia pętli.
# Pętla pozwala wielokrotnie wykonywać ten sam fragment kodu.
# True to wartość logiczna oznaczająca prawdę (typ bool).
# Przeciwieństwem True jest False, czyli fałsz.
# Ponieważ warunek True jest zawsze prawdziwy, pętla będzie
# wykonywać się bez końca, dopóki nie zostanie przerwana.
# Dwukropek ":" rozpoczyna blok instrukcji należących do pętli.
# Instrukcje należące do pętli muszą posiadać odpowiednie wcięcie.
while True:

    # wiek to nazwa zmiennej przechowującej wiek użytkownika.
    # Zmienna pozwala przechowywać wartość i odwoływać się do niej
    # w dalszej części programu za pomocą jej nazwy.
    # Znak "=" jest operatorem przypisania, który przypisuje wynik
    # wyrażenia po prawej stronie do zmiennej po lewej stronie.

    # input() to funkcja służąca do pobierania danych od użytkownika.
    # Nawiasy okrągłe () służą do wywołania funkcji i przekazywania
    # jej argumentów, czyli wartości potrzebnych do jej działania.
    # Tekst w cudzysłowie jest argumentem funkcji input().
    # Zostanie on wyświetlony użytkownikowi przed pobraniem danych.
    # Funkcja będzie oczekiwała na wpisanie wartości i naciśnięcie Enter.

    # input() zawsze zwraca dane w postaci tekstu (typ str).
    # Nawet jeżeli użytkownik wpisze 20, otrzymamy tekst "20".

    # int() służy do konwersji wartości na liczbę całkowitą.
    # Nazwa int pochodzi od angielskiego słowa integer.
    # Dzięki int() możemy zamienić tekst "20" na liczbę 20.

    # Funkcje zagnieżdżone wykonują się tutaj od środka.
    # Najpierw input() pobiera tekst, następnie int() zamienia
    # go na liczbę całkowitą, a wynik trafia do zmiennej wiek.

    # Cztery spacje na początku instrukcji oznaczają,
    # że należy ona do bloku pętli while.
    wiek = int(input("Podaj swój wiek: "))

    # if oznacza "jeżeli" i rozpoczyna instrukcję warunkową.
    # Instrukcja warunkowa pozwala wykonać określony fragment kodu
    # tylko wtedy, gdy podany warunek jest prawdziwy.

    # Znak "<" jest operatorem porównania i oznacza "mniejsze niż".
    # Sprawdzamy, czy wartość zmiennej wiek jest mniejsza od 0.
    # Wynikiem porównania jest True lub False.

    # Przykładowo:
    # -5 < 0 daje True.
    # 20 < 0 daje False.

    # Dwukropek rozpoczyna blok instrukcji wykonywanych wtedy,
    # gdy warunek jest prawdziwy.
    if wiek < 0:

        # print() to funkcja służąca do wyświetlania informacji.
        # Tekst zapisany w cudzysłowie jest wartością typu str.
        # Nawiasy zawierają argument przekazywany do funkcji print().

        # Instrukcja posiada osiem spacji wcięcia, ponieważ znajduje
        # się wewnątrz instrukcji if, która należy do pętli while.

        # Komunikat zostanie wyświetlony tylko wtedy, gdy podany
        # przez użytkownika wiek jest mniejszy od 0.
        # Następnie program rozpocznie kolejny obieg pętli while
        # i ponownie poprosi użytkownika o podanie wieku.
        print("Błędny wiek, spróbuj jeszcze raz!")

    # else oznacza "w przeciwnym razie".
    # Blok else zostanie wykonany, jeżeli warunek if jest fałszywy.
    # W tym przypadku oznacza to, że wiek jest większy lub równy 0.
    # Po else nie podajemy warunku, ponieważ odnosi się ono
    # do sytuacji, w której poprzedni warunek nie został spełniony.
    # else musi posiadać takie samo wcięcie jak odpowiadające mu if.
    else:

        # break to instrukcja służąca do natychmiastowego
        # zakończenia najbliższej pętli.
        # Pomimo że warunek while True nadal jest prawdziwy,
        # instrukcja break powoduje opuszczenie pętli.
        # Program nie zakończy jeszcze całego działania,
        # lecz przejdzie do pierwszej instrukcji znajdującej się
        # poza pętlą while.
        break


# Brak wcięcia oznacza, że poniższa instrukcja znajduje się
# poza pętlą while.
# Program wykona ją dopiero po zakończeniu pętli.

# if sprawdza, czy wiek użytkownika jest mniejszy od 15.
# Operator "<" oznacza "mniejsze niż".
# Ponieważ wcześniej wykluczyliśmy liczby ujemne,
# warunek będzie prawdziwy dla wieku od 0 do 14 lat.
if wiek < 15:

    # Wyświetlamy komunikat informujący użytkownika,
    # że został zakwalifikowany do kategorii dzieci.
    # Jeżeli ten warunek jest prawdziwy, pozostałe bloki
    # elif oraz else należące do tej konstrukcji zostaną pominięte.
    print("Jesteś dzieckiem")


# elif jest skrótem od angielskiego "else if",
# czyli "w przeciwnym razie, jeżeli".
# Pozwala sprawdzić kolejny warunek, ale tylko wtedy,
# gdy wcześniejsze warunki były fałszywe.

# Program wie już, że wiek nie jest mniejszy od 15.
# Teraz sprawdza, czy jest mniejszy od 18.
# Warunek będzie więc spełniony dla wieku 15, 16 i 17 lat.
elif wiek < 18:

    # Wyświetlamy komunikat dotyczący osoby niepełnoletniej.
    # Instrukcja zostanie wykonana tylko wtedy,
    # gdy odpowiadający jej warunek elif jest prawdziwy.
    print("Jesteś niepełnoletni")


# Operator "==" służy do porównywania dwóch wartości.
# Sprawdza, czy wartości po obu jego stronach są równe.

# Należy odróżniać operator "=" od operatora "==".
# "=" przypisuje wartość do zmiennej.
# "==" sprawdza, czy dwie wartości są sobie równe.

# Przykładowo:
# wiek = 18  - przypisanie wartości 18 do zmiennej.
# wiek == 18 - sprawdzenie, czy zmienna ma wartość 18.

# Poniższy warunek będzie prawdziwy tylko dla wieku 18 lat.
elif wiek == 18:

    # Wyświetlamy informację, że użytkownik ma dokładnie 18 lat.
    print("Masz dokładnie 18 lat.")


# Operator "<=" składa się ze znaku mniejszości i równości.
# Oznacza "mniejsze lub równe".
# Sprawdzamy, czy wiek użytkownika jest mniejszy
# lub równy liczbie 60.

# Wcześniejsze warunki wykluczyły już wartości od 0 do 18.
# Dlatego ten blok zostanie wykonany dla wieku od 19 do 60 lat.
# Wartość 60 również spełnia ten warunek.
elif wiek <= 60:

    # Wyświetlamy komunikat dla osoby dorosłej.
    print("Jesteś dorosły")


# else zostanie wykonane, jeżeli żaden z wcześniejszych
# warunków if i elif nie został spełniony.

# Ponieważ wcześniejsze warunki obejmują wartości od 0 do 60,
# pozostają wyłącznie liczby większe od 60.
# Nie musimy więc zapisywać dodatkowego warunku wiek > 60.
else:

    # Wyświetlamy komunikat dla użytkownika,
    # który według kategorii przyjętych w programie jest seniorem.
    print("Jesteś seniorem")


# Program nie posiada obsługi błędów związanych z wpisaniem tekstu.
# Jeżeli użytkownik wpisze np. "abc", funkcja int() nie będzie mogła zamienić tego tekstu na liczbę całkowitą.
# Wystąpi wówczas wyjątek ValueError i program zakończy działanie.
# Obsługę takiego błędu można zrealizować za pomocą try i except.