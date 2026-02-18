import os


def main():
    gospodarstwa = {}
    suma_kasy = 0
    liczba_stad = int(input("\033[32mPodaj liczbę stad: \033[0m"))
    stawki = input("WYBIERZ: \n\"S\" - \033[34mstare stawki\033[0m \n\"N\" - \033[32mnowe stawki \033[0m\nWYBÓR:").upper()

    if stawki == "N":
        stawki_krew = {
            "pierwsza": 53.12, 
            "dwa_do_piec": 15.94, 
            "pow_piec": 12.04
            }
        stawki_tbc = {
            "pierwsza": 53.12, 
            "dwa_do_piec": 26.56, 
            "pow_piec": 21.25
            }
    else:
        stawki_krew = {
            "pierwsza": 23.4, 
            "dwa_do_piec": 7.02, 
            "pow_piec": 5.304
            }
        stawki_tbc = {
            "pierwsza": 23.4, 
            "dwa_do_piec": 11.7, 
            "pow_piec": 9.36
            }
    os.system('cls' if os.name == 'nt' else 'clear')
    for lp in range(1, liczba_stad + 1):
        blood = int(input(f"gosp. {lp} \033[31mKREW: \033[0m "))
        tbc = int(input(f"gosp. {lp} \033[33mTBC: \033[0m"))
        gospodarstwa[lp] = {
            "krew": blood, 
            "tbc": tbc, 
            "pieniadze_krew": policz_kase(blood, **stawki_krew), 
            "pieniadze_tbc": policz_kase(tbc, **stawki_tbc)
            }
    os.system('cls' if os.name == 'nt' else 'clear')
    for n, dane in gospodarstwa.items():
        suma_kasy += dane["pieniadze_krew"] + dane["pieniadze_tbc"]
        print(f"Gosp. {n}) krew: {round(dane["pieniadze_krew"], 2)}zł ({dane["krew"]} próbek) | tbc: {round(dane["pieniadze_tbc"], 2)}zł ({dane["tbc"]} próbek) ")
        print("-"*40)

    print(f"NALEŻNOŚĆ Z WSZYSTKICH GOSPODARSTW = \033[1;38;2;255;0;0;48;2;144;255;144m{round(suma_kasy, 2)}zł\033[0m")
    print("policzono dla nowych stawek") if stawki == "N" else print("policzono dla starych stawek")
    print()

    

def policz_kase(ilosc_prob: int, pierwsza: float, dwa_do_piec: float, pow_piec: float) -> float:
    if ilosc_prob == 0:
        return 0
    if ilosc_prob == 1:
        return pierwsza
    if ilosc_prob <= 5:
        return pierwsza + (ilosc_prob - 1) * dwa_do_piec
    return pierwsza + 4 * dwa_do_piec + (ilosc_prob - 5) * pow_piec


if __name__ == "__main__":
    while True:
        choice = int(input("WYBIERZ: \n1 aby obliczyć \n2 aby wyjść\nWYBÓR: "))
        if choice == 1:
            main()
        if choice == 2:
            break
        