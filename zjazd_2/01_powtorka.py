# Program wyświetla tabliczkę mnożenia przez 5
# dla wszystkich liczb całkowitych od 1 do 10.
# Zamiast zapisywać dziesięć osobnych instrukcji mnożenia,
# wykorzystujemy pętlę for, która automatycznie wykonuje
# te same instrukcje dla kolejnych wartości.


# for to słowo kluczowe rozpoczynające pętlę.
# Pętla for pozwala wykonywać określone instrukcje
# dla kolejnych elementów obiektu, po którym można iterować.
#
# Iteracja oznacza pojedynczy obieg pętli.
#
# liczba to nazwa zmiennej sterującej pętlą.
# Przy każdym kolejnym obiegu pętli zmienna ta otrzyma
# następną wartość pochodzącą z zakresu range().
# Nie musimy tworzyć tej zmiennej przed rozpoczęciem pętli.
#
# Słowo "in" wskazuje, skąd pętla ma pobierać kolejne wartości.
#
# range() tworzy zakres liczb całkowitych.
# Nawiasy okrągłe zawierają argumenty przekazywane do range().
# Przecinek oddziela od siebie poszczególne argumenty.
#
# Pierwszy argument, czyli 1, oznacza wartość początkową.
# Drugi argument, czyli 11, oznacza granicę końcową,
# która nie jest uwzględniana w zakresie.
#
# range(1, 11) obejmuje więc liczby:
# 1, 2, 3, 4, 5, 6, 7, 8, 9, 10.
#
# Domyślnie krok wynosi 1, czyli każda kolejna liczba
# jest większa od poprzedniej o 1.
#
# Możemy również zapisać range(1, 11, 1),
# gdzie trzeci argument oznacza wielkość kroku.
#
# Pętla wykona się dokładnie 10 razy.
# Dwukropek rozpoczyna blok instrukcji należących do pętli.
for liczba in range(1, 11):

    # wynik to zmienna przechowująca rezultat mnożenia.
    # Operator "=" przypisuje obliczoną wartość do zmiennej.
    # Znak "*" jest operatorem mnożenia.
    #
    # W matematyce mnożenie możemy zapisać jako 5 × 2.
    # W Pythonie zapisujemy je jako 5 * 2.
    #
    # Program mnoży liczbę 5 przez aktualną wartość
    # zmiennej liczba, która zmienia się przy każdej iteracji.
    #
    # Pierwsza iteracja:
    # liczba = 1, wynik = 5 * 1, czyli 5.
    #
    # Druga iteracja:
    # liczba = 2, wynik = 5 * 2, czyli 10.
    #
    # Ostatnia iteracja:
    # liczba = 10, wynik = 5 * 10, czyli 50.
    #
    # Podczas każdej iteracji poprzednia wartość zmiennej wynik
    # zostaje zastąpiona nową, właśnie obliczoną wartością.
    #
    # Wcięcie oznacza, że instrukcja należy do pętli for
    # i zostanie wykonana dla każdej liczby z zakresu.
    wynik = 5 * liczba

    # print() służy do wyświetlania informacji na ekranie.
    # Nawiasy okrągłe zawierają argument funkcji print().
    #
    # Litera f przed cudzysłowem oznacza f-string,
    # czyli formatowany napis.
    #
    # F-string umożliwia umieszczanie wartości zmiennych
    # oraz wyników wyrażeń bezpośrednio wewnątrz tekstu.
    #
    # Nawiasy klamrowe {} wskazują miejsce, w którym Python
    # ma wstawić wartość zmiennej lub wynik wyrażenia.
    #
    # {liczba} zostanie zastąpione aktualną wartością zmiennej liczba.
    # {wynik} zostanie zastąpione aktualną wartością zmiennej wynik.
    #
    # Znak "x" wewnątrz cudzysłowu jest zwykłym tekstem.
    # Nie jest operatorem mnożenia.
    #
    # Znak "=" wewnątrz cudzysłowu również jest zwykłym tekstem.
    # Nie wykonuje przypisania wartości.
    #
    # Przykładowo, jeżeli liczba = 3 i wynik = 15,
    # f-string utworzy napis "5 x 3 = 15".
    #
    # Funkcja print() domyślnie kończy wyświetlanie znakiem
    # nowej linii, dlatego każdy wynik pojawi się osobno.
    #
    # Znak # na końcu instrukcji rozpoczyna komentarz.
    print(f"5 x {liczba} = {wynik}") #

    # Poniższa instrukcja przedstawia alternatywny sposób
    # wyświetlania tego samego wyniku, bez użycia f-stringa.
    #
    # Funkcja print() może otrzymywać kilka argumentów.
    # Poszczególne argumenty oddzielamy przecinkami.
    #
    # "5 x" - pierwszy argument, wartość tekstowa.
    # liczba - drugi argument, wartość zmiennej liczba.
    # "=" - trzeci argument, wartość tekstowa.
    # wynik - czwarty argument, wartość zmiennej wynik.
    #
    # Funkcja print() domyślnie oddziela argumenty spacjami.
    # Dzięki temu otrzymamy np. napis "5 x 3 = 15".
    #
    # Znak # na początku linii powoduje, że cała instrukcja
    # jest komentarzem i Python jej nie wykonuje.
    #
    # Aby wykonać tę instrukcję, należy usunąć znak #.
    # Jeżeli obie instrukcje print() będą aktywne,
    # każdy wynik zostanie wyświetlony dwukrotnie.
    #print("5 x", liczba, "=", wynik)