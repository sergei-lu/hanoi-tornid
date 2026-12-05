# Hanoi tornid
Matemaatilise seaduspärasuse uurimine Hanoi tornide näitel

## Projekti kirjeldus:
Projekti eesmärk on uurida matemaatilist seaduspärasust Hanoi tornide ülesande näitel ning demonstreerida ketaste arvu suurenemise mõju vajalike käikude arvule.

Projekti käigus luuakse Pythonis interaktiivne konsooliprogramm, mis arvutab ketaste ümbertõstmiseks vajalike käikude minimaalse arvu ja võrdleb saadud tulemusi matemaatilise valemiga.

## Matemaatiline mudel

Uuritav seaduspärasus:

$$
\mathbf{M(n) = 2M(n-1) + 1}
$$

Teoreetiline valem:

$$
\mathbf{M(n) = 2^n - 1}
$$

Iga uue ketta lisamisel kahekordistub eelnev käikude arv ning lisandub üks täiendav käik.

## Hanoi tornide reeglid

1. Kasutada võib kolme varrast.
2. Ühe käiguga võib liigutada ainult ühte ketast.
3. Suuremat ketast ei tohi asetada väiksema ketta peale.
4. Eesmärk on tõsta kogu ketaste püramiid algselt vardalt sihtvardale.

## Projekti eesmärgid

- Arvutada vajalike käikude arv Pythonis.
- Kasutada programmi loomisel tsükleid ja kasutaja loodud funktsioone.
- Võrrelda arvutatud tulemusi teoreetilise valemiga.
- Esitada tulemused tabelina ja võimalusel graafiliselt.
- Põhjendada matemaatilise induktsiooni abil seaduspärasuse kehtivust kõigi naturaalarvude korral.

## Kasutatavad tehnoloogiad

- Python
- Git
- GitHub

Näidis: 
Ketaste arv: 1, 2, 3, 4, 5

Minimaalne käikude arv: 1, 3, 7, 15, 31

## Programmi käivitamine

Programmi käivitamiseks kasuta käsku: python main.py

Autorid: Sergei Luchkin, German Bauer

## Projekti tüüp

Õppeprojekt / Python programmeerimine
