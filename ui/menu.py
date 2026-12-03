from ui import auth_ui
from ui import animal_ui
from ui import owner_ui
import services.export_service as export_service

def menu(user):
    while True:
        print("\n----- ╨г╨з╨Б╨в ╨Ц╨Ш╨Т╨Ю╨в╨Э╨л╨е ╨Я╨а╨Ш╨о╨в╨Р -----")
        print(f"╨Я╨╛╨╗╤М╨╖╨╛╨▓╨░╤В╨╡╨╗╤М: {user.username}")

        if user.role == "admin":
            print("╨а╨╛╨╗╤М: ╨Р╨┤╨╝╨╕╨╜╨╕╤Б╤В╤А╨░╤В╨╛╤А")
            print("1. ╨Ф╨╛╨▒╨░╨▓╨╕╤В╤М ╨╢╨╕╨▓╨╛╤В╨╜╨╛╨╡")
            print("2. ╨Я╨╛╨║╨░╨╖╨░╤В╤М ╨▓╤Б╨╡╤Е ╨╢╨╕╨▓╨╛╤В╨╜╤Л╤Е")
            print("3. ╨Э╨░╨╣╤В╨╕ ╨╢╨╕╨▓╨╛╤В╨╜╨╛╨╡")
            print("4. ╨Ш╨╖╨╝╨╡╨╜╨╕╤В╤М ╤Б╤В╨░╤В╤Г╤Б ╨╢╨╕╨▓╨╛╤В╨╜╨╛╨│╨╛")
            print("5. ╨г╨┤╨░╨╗╨╕╤В╤М ╨╢╨╕╨▓╨╛╤В╨╜╨╛╨╡")
            print("6. ╨Э╨░╨╖╨╜╨░╤З╨╕╤В╤М ╨▓╨╗╨░╨┤╨╡╨╗╤М╤Ж╨░ ╨╢╨╕╨▓╨╛╤В╨╜╨╛╨╝╤Г")
            print("7. ╨Ф╨╛╨▒╨░╨▓╨╕╤В╤М ╨▓╨╗╨░╨┤╨╡╨╗╤М╤Ж╨░")
            print("8. ╨Я╨╛╨║╨░╨╖╨░╤В╤М ╨▓╤Б╨╡╤Е ╨▓╨╗╨░╨┤╨╡╨╗╤М╤Ж╨╡╨▓")
            print("9. ╨Ш╨╖╨╝╨╡╨╜╨╕╤В╤М ╨┤╨░╨╜╨╜╤Л╨╡ ╨▓╨╗╨░╨┤╨╡╨╗╤М╤Ж╨░")
            print("10. ╨г╨┤╨░╨╗╨╕╤В╤М ╨▓╨╗╨░╨┤╨╡╨╗╤М╤Ж╨░")
            print("11. ╨б╨╛╨╖╨┤╨░╤В╤М ╤Б╨╛╤В╤А╤Г╨┤╨╜╨╕╨║╨░")
            print("12. ╨г╨┤╨░╨╗╨╕╤В╤М ╤Б╨╛╤В╤А╤Г╨┤╨╜╨╕╨║╨░")
            print("13. ╨н╨║╤Б╨┐╨╛╤А╤В ╨┤╨░╨╜╨╜╤Л╤Е")

        else:
            print("╨а╨╛╨╗╤М: ╨б╨╛╤В╤А╤Г╨┤╨╜╨╕╨║")
            print("2. ╨Я╨╛╨║╨░╨╖╨░╤В╤М ╨▓╤Б╨╡╤Е ╨╢╨╕╨▓╨╛╤В╨╜╤Л╤Е")
            print("3. ╨Э╨░╨╣╤В╨╕ ╨╢╨╕╨▓╨╛╤В╨╜╨╛╨╡")
            print("8. ╨Я╨╛╨║╨░╨╖╨░╤В╤М ╨▓╤Б╨╡╤Е ╨▓╨╗╨░╨┤╨╡╨╗╤М╤Ж╨╡╨▓")
            
        print("0. ╨Т╤Л╤Е╨╛╨┤")

        choice = input("╨Т╤Л╨▒╨╡╤А╨╕╤В╨╡ ╨┤╨╡╨╣╤Б╤В╨▓╨╕╨╡: ")

        if choice == "1" and user.role == "admin":
            animal_ui.add_animal()

        elif choice == "2":
            animal_ui.show_animals()

        elif choice == "3":
            animal_ui.search_animal()

        elif choice == "4" and user.role == "admin":
            animal_ui.change_animal_status()

        elif choice == "5" and user.role == "admin":
            animal_ui.delete_animal()

        elif choice == "6" and user.role == "admin":
            animal_ui.assign_animal_owner()

        elif choice == "7" and user.role == "admin":
            owner_ui.add_owner()

        elif choice == "8":
            owner_ui.show_owners()

        elif choice == "9" and user.role == "admin":
            owner_ui.edit_owner()

        elif choice == "10" and user.role == "admin":
            owner_ui.delete_owner()

        elif choice == "11" and user.role == "admin":
            auth_ui.add_employee(user)
            
        elif choice == "12" and user.role == "admin":
            auth_ui.delete_employee(user)

        elif choice == '13' and user.role == "admin":
            export_service.export_all()

        elif choice == "0":
            print("╨а╨░╨▒╨╛╤В╨░ ╨┐╤А╨╛╨│╤А╨░╨╝╨╝╤Л ╨╖╨░╨▓╨╡╤А╤И╨╡╨╜╨░.")
            break

        else:
            print("╨Э╨╡╨┤╨╛╤Б╤В╤Г╨┐╨╜╨╛╨╡ ╨┤╨╡╨╣╤Б╤В╨▓╨╕╨╡ ╨╕╨╗╨╕ ╨╜╨╡╨▓╨╡╤А╨╜╤Л╨╣ ╨▓╤Л╨▒╨╛╤А.")
