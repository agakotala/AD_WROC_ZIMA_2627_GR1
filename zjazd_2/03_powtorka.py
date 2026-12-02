# Program odlicza od liczby 10 do liczby 1.
# W każdym obiegu pętli wyświetla aktualną wartość zmiennej x,
# a następnie zmniejsza ją o 1.
# Pętla kończy działanie, kiedy wartość zmiennej x osiągnie 0.

# Tworzymy zmienną o nazwie x.
# Nazwa zmiennej jest wybierana przez programistę.
# Zamiast x moglibyśmy użyć np. licznik lub liczba.

# Operator "=" służy do przypisywania wartości do zmiennych.
# Przypisuje wartość po prawej stronie do zmiennej po lewej stronie.

# Liczba 10 jest liczbą całkowitą, czyli wartością typu int.
# Python automatycznie rozpoznaje typ przypisanej wartości.
# Nie musimy wcześniej określać typu zmiennej.

# Zmienna x będzie przechowywać aktualną liczbę,
# którą program ma wyświetlić.
x = 10


# while oznacza "dopóki" i służy do tworzenia pętli warunkowej.
# Pętla while wykonuje określony fragment kodu tak długo,
# jak długo jej warunek jest prawdziwy.

# Operator ">" oznacza "większe niż".
# Porównujemy aktualną wartość zmiennej x z liczbą 0.

# Jeżeli x jest większe od 0, porównanie zwraca True.
# Jeżeli x jest mniejsze lub równe 0, porównanie zwraca False.
#
# True oraz False są wartościami logicznymi typu bool.

# Warunek jest sprawdzany przed każdym obiegiem pętli.
# Przykładowo:
# 10 > 0 daje True.
# 5 > 0 daje True.
# 1 > 0 daje True.
# 0 > 0 daje False.

# Kiedy warunek stanie się fałszywy, pętla zakończy działanie.

# Dwukropek ":" rozpoczyna blok instrukcji pętli.
# Instrukcje należące do pętli posiadają wcięcie,
# standardowo składające się z czterech spacji.
while x > 0:

    # print() jest funkcją służącą do wyświetlania informacji.
    # Nawiasy okrągłe oznaczają wywołanie funkcji.
    # Zmienna x jest argumentem przekazanym do funkcji print().
    # Nie zapisujemy x w cudzysłowie, ponieważ chcemy wyświetlić
    # wartość zmiennej, a nie tekst składający się z litery x.

    # Jeżeli x ma wartość 10:
    # print(x) wyświetli 10.
    # print("x") wyświetli x.

    # Przy każdym obiegu pętli zostanie wyświetlona aktualna
    # wartość zmiennej x.

    # Funkcja print() domyślnie przechodzi do nowej linii,
    # dlatego każda liczba zostanie wyświetlona osobno.
    print(x)

    # Operator "-=" oznacza odejmowanie i przypisanie.
    # Jest to skrócony zapis operacji:
    # x = x - 1

    # Znak "-" oznacza odejmowanie.
    # Znak "=" jest związany z przypisywaniem wartości.

    # Python pobiera aktualną wartość zmiennej x,
    # odejmuje od niej 1, a następnie przypisuje otrzymany
    # wynik ponownie do tej samej zmiennej.

    # Przykładowo, jeżeli x wynosi 10:
    # x = 10 - 1
    # Nowa wartość x wynosi 9.

    # Podczas następnego obiegu:
    # x = 9 - 1
    # Nowa wartość x wynosi 8.

    # Instrukcja powoduje, że wartość zmiennej x stopniowo
    # zmniejsza się i zbliża do 0.

    # Bez tej instrukcji wartość x cały czas wynosiłaby 10,
    # warunek x > 0 byłby zawsze prawdziwy,
    # a program wyświetlałby liczbę 10 bez końca.
    # Po wykonaniu odejmowania program wróci do początku
    # pętli while i ponownie sprawdzi jej warunek.
    x -= 1 #skrocona wersja zapisu x = x - 1


# Po wyświetleniu liczby 1 program zmniejszy wartość x do 0.
# Następnie sprawdzi warunek 0 > 0, który zwróci False.
# Pętla zostanie zakończona.
# Liczba 0 nie zostanie wyświetlona, ponieważ nie spełnia warunku pętli.