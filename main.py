from helper import get_companies, get_recorded_companies, write_to_csv
from colorama import Fore, Back, Style


already_recorded_companies = get_recorded_companies()
scrapping_locatiion = input("From where do you want to scrap (DMC, DPC, DSC) [Default: DMC]: ")
if not scrapping_locatiion.strip():
    scrapping_location = "DMC"

page = 0
while True:

    print(Fore.GREEN,f"Extracting page : {page}")
    # get companies
    companies = get_companies(page=page, source=scrapping_locatiion)

    if len(companies) == 0:
        print(Fore.LIGHTRED_EX,"All companies already extracted, going to next page")
        page += 1
        continue

    # remove companies if its already recorded
    data_to_write = []
    for comp in companies:
        if comp.get("Id") in already_recorded_companies:
            print(Fore.RED,f"Already recorded : {comp.get("Id")} -- Removed")
        else:
            data_to_write.append(comp)
    
    print(Fore.CYAN,"Writing Data to csv : ", " | ".join([comp.get("Name") for comp in data_to_write]))
    # write to csv
    write_to_csv(data_to_write=data_to_write)

    # incriment page count
    page += 1